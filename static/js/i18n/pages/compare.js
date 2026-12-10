/* DermaCheckerBD — বাংলা অনুবাদ: Multi-Image Compare
 * ফাইল: static/js/i18n/pages/compare.js
 * প্রিফিক্স: mi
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
    // mi.agreement
    "mi.agreement": "এগ্রিমেন্ট",
    // mi.choose_two
    "mi.choose_two": "তুলনা করতে অন্তত ২টি ছবি নির্বাচন করুন।",
    // mi.compare
    "mi.compare": "প্রেডিকশন তুলনা করুন",
    // mi.confidence
    "mi.confidence": "কনফিডেন্স:",
    // mi.disagreeing
    "mi.disagreeing": "ডিসএগ্রিয়িং ছবি",
    // mi.disagrees
    "mi.disagrees": "অসম্মত",
    // mi.disclaimer
    "mi.disclaimer": "এই ফিচার স্বয়ংক্রিয়ভাবে প্রেডিকশন গড় করে না বা উন্নত অ্যাকিউরেসি দাবি করে না।",
    // mi.drop_hint
    "mi.drop_hint": "JPG, PNG, WEBP · প্রতিটি সর্বোচ্চ 10 MB · ২-{{ max_images }} ছবি",
    // mi.eyebrow
    "mi.eyebrow": "মাল্টি-ইমেজ ডিসএগ্রিমেন্ট",
    // mi.file_too_large
    "mi.file_too_large": "প্রতিটি ছবির আকার সর্বোচ্চ 10 MB হতে পারে।",
    // mi.files_selected
    "mi.files_selected": "{{ count }}টি ছবি নির্বাচন করা হয়েছে",
    // mi.how_1
    "mi.how_1": "প্রতিটি ছবির নিজস্ব প্রেডিকশন।",
    // mi.how_2
    "mi.how_2": "মোডাল (সর্বাধিক-সাধারণ) টপ ক্লাস চিহ্নিত।",
    // mi.how_3
    "mi.how_3": "এগ্রিমেন্ট = মোডাল ক্লাসের সাথে ম্যাচিং ছবির %।",
    // mi.how_4
    "mi.how_4": "এগ্রিমেন্ট < 66% হলে, কেস তাৎপর্যপূর্ণ ডিসএগ্রিমেন্ট হিসেবে চিহ্নিত।",
    // mi.how_computed
    "mi.how_computed": "ডিসএগ্রিমেন্ট কীভাবে গণনা হয়",
    // mi.image_num
    "mi.image_num": "ছবি #",
    // mi.modal_class
    "mi.modal_class": "মোডাল ক্লাস",
    // mi.per_image
    "mi.per_image": "প্রতি-ইমেজ প্রেডিকশন",
    // mi.recommendation
    "mi.recommendation": "সুপারিশ:",
    // mi.same_lesion
    "mi.same_lesion": "একই লেসনের",
    // mi.select_multiple
    "mi.select_multiple": "একই লেসনের একাধিক ছবি নির্বাচন করুন",
    // mi.selected_files
    "mi.selected_files": "নির্বাচিত ছবি",
    // mi.significant_disagree
    "mi.significant_disagree": "তাৎপর্যপূর্ণ ডিসএগ্রিমেন্ট সনাক্ত। আমরা পেশাদার ডার্মাটোলজি পর্যালোচনা সুপারিশ করি।",
    // mi.subtitle
    "mi.subtitle": "একই লেসনের ২-{{ max_images }} ছবি আপলোড করুন ভিন্ন কোণ বা আলো থেকে। আমরা ডিসএগ্রিমেন্ট দেখাব।",
    // mi.title
    "mi.title": "একাধিক ছবি তুলনা",
    // mi.too_many
    "mi.too_many": "একসাথে সর্বোচ্চ {{ max }}টি ছবি নির্বাচন করা যাবে।",
    // mi.unsupported_file
    "mi.unsupported_file": "শুধু JPG, PNG বা WEBP ছবি সমর্থিত।",
  });
})();
