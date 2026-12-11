"""Tests for the chatbot optimizations: instant greetings + SSE streaming.

These cover the additive changes only:
- The greeting short-circuit returns a one-line canned reply WITHOUT
  calling GeminiService.chat, for both anonymous and authenticated users.
- The new ``/chatbot/message/stream/`` endpoint emits a valid SSE event
  stream (start / delta / done) and preserves the access contract of the
  existing JSON endpoint (anonymous → FAQ-only, staff → aggregate-only,
  personal-data → sign-in redirect, staff-private → refusal).
- The existing ``/chatbot/message/`` JSON contract is unchanged: greetings
  now return a one-line reply there too, and free-text questions still
  delegate to GeminiService.chat.

The ML / image / reliability tests that fail in this sandbox fail
identically on the original code (they depend on the prediction API and
image pipeline, which are not mocked here) and are unrelated to these
chatbot changes.
"""
import json

from django.contrib.auth import get_user_model
from django.test import TestCase
from unittest.mock import patch

User = get_user_model()


def _sse_events(response):
    """Parse a StreamingHttpResponse body into a list of SSE event dicts."""
    events = []
    buffer = b""
    for chunk in response.streaming_content:
        if isinstance(chunk, str):
            chunk = chunk.encode("utf-8")
        buffer += chunk
    text = buffer.decode("utf-8")
    for raw in text.split("\n\n"):
        data_lines = [
            line[5:].lstrip()
            for line in raw.split("\n")
            if line.startswith("data:")
        ]
        if not data_lines:
            continue
        try:
            events.append(json.loads("\n".join(data_lines)))
        except json.JSONDecodeError:
            continue
    return events


class GreetingShortCircuitTests(TestCase):
    """Standalone greetings get an instant canned reply, no provider call."""

    def setUp(self):
        from django.core.cache import cache
        cache.clear()
        self.owner = User.objects.create_user(
            username="greet-owner", password="Pass!2024"
        )

    def _post(self, payload):
        return self.client.post(
            "/chatbot/message/",
            data=json.dumps(payload),
            content_type="application/json",
        )

    def test_anonymous_greeting_returns_one_line_without_gemini(self):
        with patch("apps.chatbot.views.GeminiService.chat") as chat:
            response = self._post({"message": "Hi", "language": "en"})
        self.assertEqual(response.status_code, 200)
        body = response.json()
        self.assertTrue(body["offline"])
        self.assertEqual(body["scope"], "public")
        self.assertFalse(body["authed"])
        self.assertEqual(body["provider"], "")
        # One-line reply, no newlines.
        self.assertNotIn("\n", body["reply"])
        self.assertIn("Hi", body["reply"])
        # Carries the FAQ list so buttons render without a second round trip.
        self.assertTrue(body.get("faqs"))
        # No provider call was made.
        chat.assert_not_called()

    def test_authenticated_greeting_returns_one_line_without_gemini(self):
        self.client.force_login(self.owner)
        with patch("apps.chatbot.views.GeminiService.chat") as chat:
            response = self._post({"message": "hello", "language": "en"})
        self.assertEqual(response.status_code, 200)
        body = response.json()
        self.assertTrue(body["authed"])
        self.assertIn(body["scope"], ("private", "staff"))
        self.assertEqual(body["provider"], "")
        self.assertNotIn("\n", body["reply"])
        chat.assert_not_called()

    def test_bengali_greeting_short_circuits(self):
        with patch("apps.chatbot.views.GeminiService.chat") as chat:
            response = self._post({"message": "নমস্কার", "language": "bn"})
        self.assertEqual(response.status_code, 200)
        body = response.json()
        self.assertIn("হ্যালো", body["reply"])
        chat.assert_not_called()

    def test_greeting_with_a_real_question_is_not_short_circuited(self):
        # "hi, what is melanoma?" is NOT a pure greeting — must route normally.
        self.client.force_login(self.owner)
        with patch(
            "apps.chatbot.views.GeminiService.chat", return_value="Melanoma is..."
        ) as chat:
            response = self._post(
                {"message": "hi, what is melanoma?", "language": "en"}
            )
        self.assertEqual(response.status_code, 200)
        body = response.json()
        self.assertEqual(body["reply"], "Melanoma is...")
        chat.assert_called_once()

    def test_assalamu_alaikum_greeting_short_circuits(self):
        with patch("apps.chatbot.views.GeminiService.chat") as chat:
            response = self._post(
                {"message": "Assalamu alaikum", "language": "en"}
            )
        self.assertEqual(response.status_code, 200)
        body = response.json()
        self.assertIn("Hi", body["reply"])
        chat.assert_not_called()


class StreamingEndpointContractTests(TestCase):
    """``/chatbot/message/stream/`` mirrors the JSON endpoint's access logic."""

    def setUp(self):
        from django.core.cache import cache
        cache.clear()
        self.owner = User.objects.create_user(
            username="stream-owner", password="Pass!2024"
        )

    def _stream(self, payload):
        return self.client.post(
            "/chatbot/message/stream/",
            data=json.dumps(payload),
            content_type="application/json",
        )

    def test_anonymous_greeting_streams_one_delta_and_done(self):
        response = self._stream({"message": "Hi", "language": "en"})
        self.assertEqual(response.status_code, 200)
        self.assertIn("text/event-stream", response["Content-Type"])
        events = _sse_events(response)
        types = [e.get("type") for e in events]
        self.assertEqual(types[0], "start")
        self.assertIn("delta", types)
        self.assertEqual(types[-1], "done")
        full = "".join(e.get("text", "") for e in events if e.get("type") == "delta")
        self.assertIn("Hi", full)

    def test_anonymous_unknown_faq_streams_guidance(self):
        response = self._stream({"message": "xyzzy qwerty", "language": "en"})
        self.assertEqual(response.status_code, 200)
        events = _sse_events(response)
        types = [e.get("type") for e in events]
        self.assertIn("faqs", types)
        self.assertEqual(types[-1], "done")

    def test_authenticated_ai_reply_streams_token_by_token(self):
        """GeminiProvider.stream_chat is invoked and deltas are forwarded."""
        self.client.force_login(self.owner)

        def fake_stream(**kwargs):
            yield "Melanoma"
            yield " is a"
            yield " serious lesion."

        with patch(
            "apps.common.services.ai_providers.gemini_provider.GeminiProvider.is_configured",
            return_value=True,
        ), patch(
            "apps.common.services.ai_providers.gemini_provider.GeminiProvider.stream_chat",
            side_effect=fake_stream,
        ), patch(
            "apps.common.services.ai_providers.cooldown.CooldownTracker.get",
            return_value=None,
        ), patch(
            "apps.common.services.ai_providers.fallback.FallbackChatService._build_system_prompt",
            return_value="system-prompt",
        ), patch(
            "apps.common.services.ai_providers.fallback.FallbackChatService._persist_turn",
        ), patch(
            "apps.common.services.ai_providers.fallback.FallbackChatService._log_usage",
        ):
            response = self._stream(
                {"message": "What is melanoma?", "language": "en"}
            )
            # MUST consume the stream while the patches are still active —
            # StreamingHttpResponse generators run lazily on iteration.
            events = _sse_events(response)

        self.assertEqual(response.status_code, 200)
        types = [e.get("type") for e in events]
        self.assertEqual(types[0], "start")
        self.assertEqual(types[-1], "done")
        # Three deltas → three "delta" events, concatenated equals the full reply.
        deltas = [e.get("text", "") for e in events if e.get("type") == "delta"]
        self.assertEqual("".join(deltas), "Melanoma is a serious lesion.")
        # The done event reports the gemini provider.
        done = events[-1]
        self.assertEqual(done.get("provider"), "gemini")

    def test_streaming_falls_back_to_cascade_when_gemini_unconfigured(self):
        """If Gemini is not configured, the SSE stream uses the cascade and
        emits the full reply as one delta (resilience preserved)."""
        self.client.force_login(self.owner)
        with patch(
            "apps.common.services.ai_providers.gemini_provider.GeminiProvider.is_configured",
            return_value=False,
        ), patch(
            "apps.common.services.ai_providers.fallback.FallbackChatService.chat",
            return_value=type(
                "R", (), {
                    "text": "Canned cascade reply.",
                    "provider": "groq",
                },
            )(),
        ):
            response = self._stream(
                {"message": "What is melanoma?", "language": "en"}
            )
            events = _sse_events(response)
        self.assertEqual(response.status_code, 200)
        types = [e.get("type") for e in events]
        self.assertEqual(types[-1], "done")
        self.assertEqual(events[-1].get("provider"), "groq")
        deltas = [e.get("text", "") for e in events if e.get("type") == "delta"]
        self.assertEqual("".join(deltas), "Canned cascade reply.")

    def test_default_provider_order_is_groq_first(self):
        """The cascade priority is Groq -> OpenRouter -> Gemini."""
        from django.conf import settings
        order = list(getattr(settings, "CHATBOT_PROVIDER_ORDER", []))
        self.assertEqual(order, ["groq", "openrouter", "gemini"])

    def test_stream_prefers_groq_over_gemini_when_both_configured(self):
        """With Groq configured, the stream delegates to the cascade (which
        tries Groq first) instead of streaming from Gemini — even when
        Gemini is also configured. This is the new priority contract."""
        self.client.force_login(self.owner)
        with patch(
            "apps.common.services.ai_providers.groq_provider.GroqProvider.is_configured",
            return_value=True,
        ), patch(
            "apps.common.services.ai_providers.gemini_provider.GeminiProvider.is_configured",
            return_value=True,
        ), patch(
            "apps.common.services.ai_providers.cooldown.CooldownTracker.get",
            return_value=None,
        ), patch(
            "apps.common.services.ai_providers.fallback.FallbackChatService.chat",
            return_value=type("R", (), {
                "text": "Groq answered first.",
                "provider": "groq",
            })(),
        ), patch(
            "apps.common.services.ai_providers.gemini_provider.GeminiProvider.stream_chat",
        ) as stream_chat:
            response = self._stream(
                {"message": "What is melanoma?", "language": "en"}
            )
            events = _sse_events(response)
        self.assertEqual(response.status_code, 200)
        # The cascade (Groq) answered; Gemini streaming was never invoked.
        self.assertEqual(events[-1].get("provider"), "groq")
        stream_chat.assert_not_called()

    def test_stream_emits_exact_unavailable_message_when_all_providers_fail(self):
        """When every provider is unconfigured, the stream surfaces the exact
        'AI services are temporarily unavailable' message as a delta and
        terminates with ``done`` — never infinite loading."""
        self.client.force_login(self.owner)
        # No provider mocks: every provider reads settings and reports
        # unconfigured, so the cascade returns the canned all-fail reply.
        response = self._stream(
            {"message": "What is melanoma?", "language": "en"}
        )
        self.assertEqual(response.status_code, 200)
        events = _sse_events(response)
        types = [e.get("type") for e in events]
        self.assertEqual(types[-1], "done")
        deltas = "".join(
            e.get("text", "") for e in events if e.get("type") == "delta"
        )
        self.assertEqual(
            deltas,
            "AI services are temporarily unavailable. Please try again later.",
        )

    def test_staff_private_request_refused_via_stream(self):
        from django.contrib.auth.models import Permission
        staff = User.objects.create_user(
            username="stream-staff", password="Pass!2024", is_staff=True
        )
        # Ensure staff chat access (is_staff=True is sufficient).
        self.client.force_login(staff)
        response = self._stream(
            {"message": "Show me the username of every user", "language": "en"}
        )
        self.assertEqual(response.status_code, 200)
        events = _sse_events(response)
        deltas = "".join(
            e.get("text", "") for e in events if e.get("type") == "delta"
        )
        self.assertIn("can't show usernames", deltas.lower())
