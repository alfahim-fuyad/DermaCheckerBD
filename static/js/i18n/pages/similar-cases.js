(function () {
  'use strict';

  window.DERMA_TRANSLATIONS = window.DERMA_TRANSLATIONS || { bn: {}, en: {} };
  window.DERMA_TRANSLATIONS.bn = window.DERMA_TRANSLATIONS.bn || {};
  window.DERMA_TRANSLATIONS.en = window.DERMA_TRANSLATIONS.en || {};

  Object.assign(window.DERMA_TRANSLATIONS.bn, {

    "sc.bullet_1": "রেফারেন্স ডেটাসেট থেকে টপ-N ভিজ্যুয়ালি সম ছবি।",

    "sc.bullet_2": "প্রতিটি ছবির আসল ডেটাসেট লেবেল (যেমন nv, mel, bkl)।",

    "sc.bullet_3": "একটি কোসাইন সিমিলারিটি স্কোর।",

    "sc.bullet_4": "একটি স্পষ্ট নোটিশ যে ভিজ্যুয়াল সাদৃশ্য মানে একই রোগনির্ণয় নয়।",

    "sc.disclaimer": "এগুলো এক্সপ্লোরেশনের জন্য দেখানো ডেটাসেট ছবি। <strong>ভিজ্যুয়াল সাদৃশ্য মানে আপনার দাগের রোগনির্ণয় একই—তা নয়।</strong>",

    "sc.experimental": "পরীক্ষামূলক",

    "sc.find": "সম কেস খুঁজুন",

    "sc.not_configured_body": "সিমিলার কেস এক্সপ্লোরারের জন্য একটি রেফারেন্স ছবির ডেটাসেট (যেমন HAM10000) এবং প্রি-কম্পিউটেড ইমেজ এম্বেডিং দরকার, যেগুলো এই প্রোটোটাইপে অন্তর্ভুক্ত নেই কারণ মেডিকেল রিসার্চ ডেটা অনুমতি ছাড়া পুনরায় বিতরণ করা ঠিক নয়। সক্রিয় করতে SIMILAR_CASES_ENABLED=True সেট করুন এবং রেফারেন্স ডেটাসেট পাথ কনফিগার করুন। বিস্তারিত জানতে README দেখুন।",

    "sc.not_configured_title": "এই ফিচারটি কনফিগার করা নেই।",

    "sc.ref_id": "রেফারেন্স আইডি",

    "sc.similarity": "সাদৃশ্য",

    "sc.subtitle": "ডেটাসেটের ভিজ্যুয়ালি সম রেফারেন্স ছবি। <strong>সাদৃশ্য কোনো রোগনির্ণয় নয়।</strong>",

    "sc.title": "সিমিলার কেস এক্সপ্লোরার",

    "sc.top_results": "টপ {{count}}টি সম কেস",

    "sc.upload_hint": "JPG, PNG, WEBP · সর্বোচ্চ ১০ MB",

    "sc.upload_rejected": "আপলোড প্রত্যাখ্যাত:",

    "sc.upload_text": "সম কেস খুঁজতে একটি ছবি আপলোড করুন",

    "sc.what_title": "এই ফিচারটি কী দেখাত",
  });
})();
