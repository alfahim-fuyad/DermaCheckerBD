/* DermaCheckerBD — বাংলা অনুবাদ: Reliability Dashboard
 * ফাইল: static/js/i18n/pages/reliability-dashboard.js
 * প্রিফিক্স: rd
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
    // rd.analyze_image
    "rd.analyze_image": "একটি ছবি বিশ্লেষণ করুন",
    // rd.average_agreement
    "rd.average_agreement": "গড় এগ্রিমেন্ট",
    // rd.chart_limit
    "rd.chart_limit": "চার্টে সাম্প্রতিক সর্বোচ্চ ২০টি চেক দেখানো হয়েছে; সারাংশে সর্বোচ্চ ২০০টি ব্যবহৃত হয়েছে।",
    // rd.confidence_body
    "rd.confidence_body": "একটি ছবিতে উচ্চ সফটম্যাক্স কনফিডেন্স শুধু বোঝায় যে মডেল অভ্যন্তরীণভাবে কনফিডেন্ট — প্রেডিকশন মেডিকেলি সঠিক তা নয়।",
    // rd.confidence_not_accuracy
    "rd.confidence_not_accuracy": "কনফিডেন্স ≠ অ্যাকিউরেসি",
    // rd.documented_metrics
    "rd.documented_metrics": "ডকুমেন্টেড মডেল মেট্রিক্স",
    // rd.ece_pending
    "rd.ece_pending": "ECE (অপেক্ষমাণ)",
    // rd.eyebrow
    "rd.eyebrow": "রিলায়েবিলিটি ড্যাশবোর্ড",
    // rd.macro_auc
    "rd.macro_auc": "ম্যাক্রো AUC",
    // rd.macro_f1
    "rd.macro_f1": "ম্যাক্রো F1",
    // rd.no_saved_stability
    "rd.no_saved_stability": "এখনো কোনো সংরক্ষিত স্টেবিলিটি ফলাফল নেই",
    // rd.no_saved_stability_sub
    "rd.no_saved_stability_sub": "সাইন ইন অবস্থায় বা এই ব্রাউজার সেশনে প্রেডিকশন চালালে তার ফল এখানে দেখা যাবে।",
    // rd.run_per_image
    "rd.run_per_image": "প্রতি-ইমেজ রিলায়েবিলিটি চেক চালান",
    // rd.saved_checks
    "rd.saved_checks": "সংরক্ষিত চেক",
    // rd.saved_stability
    "rd.saved_stability": "আপনার সংরক্ষিত প্রেডিকশনের স্টেবিলিটি",
    // rd.stability_body
    "rd.stability_body": "স্টেবিলিটি মাপে প্রেডিকশন হালকা ট্রান্সফর্মে বদলায় কিনা। একটি প্রেডিকশন নিখুঁতভাবে স্থিতিশীল এবং এখনও ভুল হতে পারে।",
    // rd.stability_not_correctness
    "rd.stability_not_correctness": "স্টেবিলিটি ≠ সঠিকতা",
    // rd.stability_scope
    "rd.stability_scope": "হালকা ছবি পরিবর্তনের পর এগ্রিমেন্ট—শুধু আপনার অ্যাকাউন্ট বা এই ব্রাউজার সেশনের সংরক্ষিত প্রেডিকশন থেকে গণনা করা। স্টেবিলিটি অ্যাকিউরেসি বা রোগ নির্ণয় নয়।",
    // rd.stable_predictions
    "rd.stable_predictions": "স্টেবল প্রেডিকশন",
    // rd.subtitle
    "rd.subtitle": "ডকুমেন্টেড টেস্ট মেট্রিক্স রিপোর্ট করা মূল্যায়ন সেটের সারাংশ। সংরক্ষিত স্টেবিলিটি ফলাফল দেখায় ছবির পরিবর্তনে আউটপুট কীভাবে বদলায়, প্রেডিকশন সঠিক কি না তা নয়।",
    // rd.test_accuracy
    "rd.test_accuracy": "টেস্ট অ্যাকিউরেসি",
    // rd.title
    "rd.title": "প্রেডিকশন রিলায়েবিলিটি ড্যাশবোর্ড",
    // rd.why_ece
    "rd.why_ece": "কেন ECE অপেক্ষমাণ:",
  });
})();
