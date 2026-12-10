/* DermaCheckerBD — বাংলা অনুবাদ: Prediction History
 * ফাইল: static/js/i18n/pages/history.js
 * প্রিফিক্স: history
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
    // history.all_classes
    "history.all_classes": "সব ক্লাস",
    // history.anon_sub
    "history.anon_sub": "এই ব্রাউজার সেশনে করা প্রেডিকশন। ডিভাইস জুড়ে রাখতে সাইন ইন করুন।",
    // history.authed_sub
    "history.authed_sub": "{{user.username}} হিসেবে সাইন ইন করার সময় করা সব বিশ্লেষণ।",
    // history.class_label
    "history.class_label": "ক্লাস",
    // history.clear_all
    "history.clear_all": "সব প্রেডিকশন মুছুন",
    // history.clear_confirm_count
    "history.clear_confirm_count": "এতে স্থায়ীভাবে মুছে যাবে",
    // history.clear_confirm_records
    "history.clear_confirm_records": "টি প্রেডিকশন রেকর্ড ও সংরক্ষিত ছবি।",
    // history.clear_confirm_title
    "history.clear_confirm_title": "সব প্রেডিকশন হিস্ট্রি মুছবেন?",
    // history.clear_confirm_warning
    "history.clear_confirm_warning": "এই কাজ ফিরিয়ে আনা যাবে না। শুধু আপনার অ্যাকাউন্ট বা এই ব্রাউজার সেশনের রেকর্ড মুছে যাবে।",
    // history.clear_filters
    "history.clear_filters": "ফিল্টার মুছুন",
    // history.delete
    "history.delete": "মুছুন",
    // history.delete_prediction_aria
    "history.delete_prediction_aria": "প্রেডিকশন মুছুন",
    // history.empty
    "history.empty": "শুরু করতে একটি ছবি আপলোড করুন।",
    // history.export_json
    "history.export_json": "JSON এক্সপোর্ট",
    // history.eyebrow
    "history.eyebrow": "আপনার রেকর্ড",
    // history.from
    "history.from": "থেকে",
    // history.match
    "history.match": "টি ম্যাচ",
    // history.matches
    "history.matches": "টি ম্যাচ",
    // history.new_scan
    "history.new_scan": "নতুন স্ক্যান",
    // history.no_match
    "history.no_match": "কোনো ম্যাচিং প্রেডিকশন নেই।",
    // history.search_label
    "history.search_label": "সার্চ",
    // history.search_placeholder
    "history.search_placeholder": "ক্লাস, নাম, রেফারেন্স ID…",
    // history.start_scan
    "history.start_scan": "একটি স্ক্যান শুরু করুন",
    // history.to
    "history.to": "পর্যন্ত",
    // history.try_clearing
    "history.try_clearing": "আপনার ফিল্টার মুছে দেখুন।",
  });
})();
