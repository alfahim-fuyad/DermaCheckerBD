import time

import requests
from django.conf import settings
from django.core.management.base import BaseCommand, CommandError

class Command(BaseCommand):
    help = "Periodically ping the app's health endpoint to prevent Render free-tier sleep."

    def add_arguments(self, parser):
        parser.add_argument(
            "--url",
            default="",
            help=(
                "Absolute health-check URL to ping (e.g. "
                "https://your-app.onrender.com/healthz/). If omitted, "
                "the command pings itself via /healthz/ relative to the "
                "current request — only useful inside a worker that "
                "shares the web service's host."
            ),
        )
        parser.add_argument(
            "--interval",
            type=int,
            default=600,
            help="Seconds between pings. Default 600 (10 minutes). Render sleeps after 15 min.",
        )
        parser.add_argument(
            "--once",
            action="store_true",
            help="Ping once and exit (useful for external cron).",
        )

    def handle(self, *args, **options):
        url = (options.get("url") or "").strip()
        interval = max(60, int(options.get("interval", 600)))
        once = bool(options.get("once"))

        if not url:
            raise CommandError(
                "--url is required. Pass the absolute URL of your deployed "
                "app's /healthz/ endpoint, e.g. "
                "https://your-app.onrender.com/healthz/"
            )

        self.stdout.write(self.style.SUCCESS(
            f"Keep-alive: pinging {url} every {interval}s"
            + (" (once)" if once else " (loop)")
        ))

        def ping():
            try:
                r = requests.get(url, timeout=10)
                ok = r.status_code == 200
                self.stdout.write(
                    f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] "
                    f"{url} -> {r.status_code} "
                    + ("OK" if ok else "WARN")
                )
            except Exception as e:
                self.stdout.write(self.style.WARNING(
                    f"[{time.strftime('%Y-%m-%d %H:%M:%S')}] "
                    f"{url} -> error: {e}"
                ))

        if once:
            ping()
            return

        while True:
            ping()
            time.sleep(interval)
