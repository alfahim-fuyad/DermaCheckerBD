/* DermaCheckerBD — বাংলা অনুবাদ: Signed-in Dashboard
 * ফাইল: static/js/i18n/pages/dashboard.js
 * প্রিফিক্স: dash, qa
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
    // dash.activity
    "dash.activity.prediction": "বিশ্লেষণ",
    "dash.activity.tracker": "ফলো-আপ",
    // dash.activity_7day
    "dash.activity_7day": "৭-দিনের প্রেডিকশন অ্যাক্টিভিটি",
    // dash.by_class
    "dash.by_class": "ক্লাস অনুযায়ী প্রেডিকশন",
    // dash.classes
    "dash.classes": "টি ক্লাস",
    // dash.eyebrow
    "dash.eyebrow": "ড্যাশবোর্ড",
    // dash.first_scan
    "dash.first_scan": "আপনার প্রথম স্ক্যান শুরু করুন",
    // dash.last_7_days
    "dash.last_7_days": "শেষ ৭ দিন",
    // dash.new_scan
    "dash.new_scan": "নতুন স্ক্যান শুরু করুন",
    // dash.no_activity
    "dash.no_activity": "এখনো কোনো অ্যাক্টিভিটি নেই",
    // dash.no_activity_sub
    "dash.no_activity_sub": "প্রেডিকশন এবং ট্র্যাক করা লেসন এখানে দেখা যাবে।",
    // dash.no_predictions
    "dash.no_predictions": "এখনো কোনো প্রেডিকশন নেই",
    // dash.no_predictions_sub
    "dash.no_predictions_sub": "আপনার প্রথম স্ক্যানের পর চার্ট এখানে দেখা যাবে।",
    // dash.quick_actions
    "dash.quick_actions": "কুইক অ্যাকশন",
    // dash.recent_activity
    "dash.recent_activity": "সাম্প্রতিক অ্যাক্টিভিটি",
    // dash.reports_available
    "dash.reports_available": "অ্যাভেইলেবল রিপোর্ট",
    // dash.saved_images
    "dash.saved_images": "সংরক্ষিত ছবি",
    // dash.subtitle
    "dash.subtitle": "আপনার ত্বক বিশ্লেষণ ওয়ার্কস্পেস — নিচের প্রতিটি সংখ্যা আপনার অ্যাকাউন্টের আসল ডেটা।",
    // dash.total_predictions
    "dash.total_predictions": "মোট প্রেডিকশন",
    // dash.tracked_lesions
    "dash.tracked_lesions": "ট্র্যাক করা লেসন",
    // dash.welcome
    "dash.welcome": "আবার স্বাগতম,",
    // qa.compare-images
    "qa.compare-images": "ছবি তুলনা",
    // qa.find-a-doctor
    "qa.find-a-doctor": "ডাক্তার খুঁজুন",
    // qa.new-prediction
    "qa.new-prediction": "নতুন প্রেডিকশন",
    // qa.reliability-check
    "qa.reliability-check": "রিলায়েবিলিটি চেক",
    // qa.skin-health-library
    "qa.skin-health-library": "ত্বক স্বাস্থ্য লাইব্রেরি",
    // qa.tracker
    "qa.tracker": "ট্র্যাকার",
    // qa.view-history
    "qa.view-history": "হিস্ট্রি দেখুন",
    // qa.warning-signs
    "qa.warning-signs": "সতর্ক লক্ষণ",
  });
})();
