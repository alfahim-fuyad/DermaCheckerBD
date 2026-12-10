/* DermaCheckerBD — বাংলা অনুবাদ: 404 / 500 Error Pages
 * ফাইল: static/js/i18n/pages/errors.js
 * প্রিফিক্স: error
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
    // error.404_message
    "error.404_message": "আপনি যে পেজটি খুঁজছেন সেটি নেই বা সরিয়ে ফেলা হয়েছে।",
    // error.404_title
    "error.404_title": "৪০৪",
    // error.500_message
    "error.500_message": "সার্ভারে কিছু সমস্যা হয়েছে। কিছুক্ষণ পর আবার চেষ্টা করুন। সমস্যা থাকলে প্রোজেক্ট মেইনটেইনারের সাথে যোগাযোগ করুন।",
    // error.500_title
    "error.500_title": "৫০০",
    // error.contact_support
    "error.contact_support": "সাপোর্টে যোগাযোগ করুন",
    // error.go_home
    "error.go_home": "হোমপেজে যান",
    // error.start_scan
    "error.start_scan": "স্ক্যান শুরু করুন",
  });
})();
