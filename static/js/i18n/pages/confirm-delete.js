/* DermaCheckerBD — বাংলা অনুবাদ: Prediction Delete Confirm
 * ফাইল: static/js/i18n/pages/confirm-delete.js
 * প্রিফিক্স: delete_predictor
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
    // delete_predictor.confirm
    "delete_predictor.confirm": "হ্যাঁ, ডিলিট করুন",
    // delete_predictor.date
    "delete_predictor.date": "তারিখ:",
    // delete_predictor.predicted
    "delete_predictor.predicted": "প্রেডিক্টেড:",
    // delete_predictor.reference
    "delete_predictor.reference": "রেফারেন্স:",
    // delete_predictor.title
    "delete_predictor.title": "এই প্রেডিকশন রেকর্ড ডিলিট করবেন?",
    // delete_predictor.warning
    "delete_predictor.warning": "এটি রেকর্ড এবং সংরক্ষিত ছবি স্থায়ীভাবে ডিলিট করবে। এই কাজটি ফিরিয়ে আনা যাবে না।",
  });
})();
