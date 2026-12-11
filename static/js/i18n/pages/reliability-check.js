/* DermaCheckerBD — বাংলা অনুবাদ: Reliability Check
 * ফাইল: static/js/i18n/pages/reliability-check.js
 * প্রিফিক্স: rel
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
    // rel.category
    "rel.category": "ক্যাটাগরি:",
    // rel.confidence
    "rel.confidence": "কনফিডেন্স:",
    // rel.disclaimer
    "rel.disclaimer": "উচ্চ এগ্রিমেন্ট স্কোর স্টেবিলিটি বোঝায় — প্রেডিকশন মেডিকেলি সঠিক তা নয়।",
    // rel.drop_text
    "rel.drop_text": "একটি ছবি ড্র্যাগ ও ড্রপ করুন",
    // rel.explain_1
    "rel.explain_1": "আমরা হালকা ইমেজ ট্রান্সফর্ম প্রয়োগ করি (ব্রাইটনেস ±15%, কনট্রাস্ট ±15%, 5° রোটেশন) এবং প্রতিটিতে প্রেডিকশন চালাই।",
    // rel.explain_2
    "rel.explain_2": "যদি টপ ক্লাস কিছু ট্রান্সফর্মে বদলায়, প্রেডিকশন আনস্টেবল।",
    // rel.eyebrow
    "rel.eyebrow": "এআই রিলায়েবিলিটি চেক",
    // rel.flipped_variants
    "rel.flipped_variants": "ফ্লিপড ভ্যারিয়েন্ট",
    // rel.matches
    "rel.matches": "ম্যাচ?",
    // rel.original
    "rel.original": "আসল",
    // rel.original_confidence
    "rel.original_confidence": "আসল কনফিডেন্স",
    // rel.original_prediction
    "rel.original_prediction": "আসল প্রেডিকশন",
    // rel.predicted_class
    "rel.predicted_class": "প্রেডিক্টেড ক্লাস",
    // rel.run_check
    "rel.run_check": "রিলায়েবিলিটি চেক চালান",
    // rel.stability
    "rel.stability": "স্টেবিলিটি (এগ্রিমেন্ট)",
    // rel.subtitle
    "rel.subtitle": "আপনার ছবির হালকা পরিবর্তিত ভার্সন জুড়ে প্রেডিকশন তুলনা করুন। স্টেবিলিটি ≠ সঠিকতা।",
    // rel.title
    "rel.title": "প্রেডিকশন রিলায়েবিলিটি চেক",
    // rel.transform
    "rel.transform": "ট্রান্সফর্ম",
    // rel.transform_results
    "rel.transform_results": "ট্রান্সফর্ম ফলাফল",
    // rel.unstable_warning
    "rel.unstable_warning": "আনস্টেবল প্রেডিকশন: টপ ক্লাস অন্তত একটি হালকা ট্রান্সফর্মে পরিবর্তিত হয়েছে। এই প্রেডিকশন অতিরিক্ত সংশয়ের সাথে বিবেচনা করুন এবং পেশাদার পর্যালোচনা নিন।",
    // rel.what_checks
    "rel.what_checks": "এটি যা চেক করে",
  });
})();
