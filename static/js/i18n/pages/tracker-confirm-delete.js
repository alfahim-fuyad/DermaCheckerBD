/* DermaCheckerBD — বাংলা অনুবাদ: Tracker Delete Confirm
 * ফাইল: static/js/i18n/pages/tracker-confirm-delete.js
 * প্রিফিক্স: trdel
 *
 * এই পেজটি নিজের অনুবাদ ফাইল base.html-এর {% block page_i18n %} ব্লকে লোড করে।
 * শেয়ার্ড কীগুলো (navbar, footer, chatbot, quality/server ইত্যাদি) common.js-এ।
 */
(function () {
  'use strict';

  window.DERMA_TRANSLATIONS = window.DERMA_TRANSLATIONS || { bn: {}, en: {} };
  window.DERMA_TRANSLATIONS.bn = window.DERMA_TRANSLATIONS.bn || {};
  window.DERMA_TRANSLATIONS.en = window.DERMA_TRANSLATIONS.en || {};

  Object.assign(window.DERMA_TRANSLATIONS.bn, {
    // trdel.confirm
    "trdel.confirm": "হ্যাঁ, ডিলিট করুন",
    // trdel.label
    "trdel.label": "লেবেল:",
    // trdel.photos
    "trdel.photos": "ছবি:",
    // trdel.reference
    "trdel.reference": "রেফারেন্স:",
    // trdel.title
    "trdel.title": "এই লেসন রেকর্ড ডিলিট করবেন?",
    // trdel.warning
    "trdel.warning": "এটি রেকর্ড এবং সকল ছবি স্থায়ীভাবে ডিলিট করবে। এই কাজটি ফিরিয়ে আনা যাবে না।",
  });
})();
