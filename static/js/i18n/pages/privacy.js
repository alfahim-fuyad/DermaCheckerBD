/* DermaCheckerBD — বাংলা অনুবাদ: Privacy & Disclaimer
 * ফাইল: static/js/i18n/pages/privacy.js
 * প্রিফিক্স: priv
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
    // priv.contact
    "priv.contact": "যোগাযোগ",
    // priv.contact_body
    "priv.contact_body": "এটি একটি বিশ্ববিদ্যালয় ক্যাপস্টোন প্রোজেক্ট। এই পলিসি সম্পর্কে উদ্বেগের জন্য প্রোজেক্ট মেইনটেইনারের সাথে যোগাযোগ করুন।",
    // priv.data_account
    "priv.data_account": "অ্যাকাউন্ট তথ্য: ইউজারনেম, ঐচ্ছিক নাম ও ইমেইল, এবং পাসওয়ার্ড (হ্যাশড)।",
    // priv.data_chatbot
    "priv.data_chatbot": "চ্যাটবট টেক্সট: আপনি ফ্লোটিং চ্যাটবটে যে বার্তা টাইপ করেন।",
    // priv.data_collected
    "priv.data_collected": "আমরা যে ডেটা সংগ্রহ করি",
    // priv.data_images
    "priv.data_images": "আপলোড করা ছবি: আপনি বিশ্লেষণের জন্য যে ছবি জমা দেন।",
    // priv.data_logs
    "priv.data_logs": "লগ: আমরা রিকোয়েস্ট মেটাডেটা লগ করি (পাথ, স্ট্যাটাস কোড, টাইমস্ট্যাম্প)।",
    // priv.data_predictions
    "priv.data_predictions": "প্রেডিকশন রেকর্ড: প্রেডিক্টেড ক্লাস, কনফিডেন্স, কোয়ালিটি রিপোর্ট, স্টেবিলিটি রিপোর্ট।",
    // priv.disclaimer_body
    "priv.disclaimer_body": "DermaCheckerBD একটি পরীক্ষামূলক গবেষণা প্রোটোটাইপ। এটি কোনো মেডিকেল ডিভাইস নয় এবং চিকিৎসা রোগনির্ণয় দেয় না। এই টুল দ্বারা উত্পাদিত সকল প্রেডিকশন, কনফিডেন্স স্কোর, স্টেবিলিটি মেট্রিক্স অযাচাইকৃত এবং ভুল হতে পারে।",
    // priv.eyebrow
    "priv.eyebrow": "গুরুত্বপূর্ণ",
    // priv.lead
    "priv.lead": "সর্বশেষ আপডেট: ২০২৬। বিশ্ববিদ্যালয় ক্যাপস্টোন প্রোজেক্ট।",
    // priv.medical_disclaimer
    "priv.medical_disclaimer": "মেডিকেল দাবিত্যাগ",
    // priv.retention
    "priv.retention": "ডেটা রিটেনশন",
    // priv.retention_body
    "priv.retention_body": "আপলোড করা ছবি ডিফল্টভাবে আপনার অ্যাকাউন্টের আজীবন রাখা হয়। IMAGE_RETENTION_DAYS সেটিং দিয়ে রিটেনশন পিরিয়ড কনফিগার করা যায়।",
    // priv.rights
    "priv.rights": "আপনার অধিকার",
    // priv.rights_body
    "priv.rights_body": "আপনি পারবেন: অ্যাকাউন্ট তৈরি, ছবি আপলোড, প্রেডিকশন হিস্ট্রি দেখুন, সংরক্ষিত রেকর্ড ডিলিট করুন।",
    // priv.sec_csrf
    "priv.sec_csrf": "প্রতিটি ফর্ম এবং স্টেট-চেঞ্জিং রিকোয়েস্টে CSRF প্রোটেকশন।",
    // priv.sec_file
    "priv.sec_file": "প্রতিটি আপলোডে ফাইল-টাইপ এবং সাইজ ভ্যালিডেশন।",
    // priv.sec_https
    "priv.sec_https": "প্রোডাকশনে HTTPS প্রয়োগ (HSTS, সিকিউর কুকিজ)।",
    // priv.sec_keys
    "priv.sec_keys": "API কী এনভায়রনমেন্ট ভেরিয়েবল থেকে পড়া হয়।",
    // priv.sec_rate
    "priv.sec_rate": "চ্যাটবট এন্ডপয়েন্টে রেট লিমিটিং।",
    // priv.sec_scoped
    "priv.sec_scoped": "সংরক্ষিত রেকর্ড অনুরোধকারী ইউজারে স্কোপড।",
    // priv.security
    "priv.security": "নিরাপত্তা",
    // priv.third_cdn
    "priv.third_cdn": "CDN-হোস্টেড Bootstrap CSS ও Lucide আইকন।",
    // priv.third_gemini
    "priv.third_gemini": "Google Gemini API — উত্তর তৈরির জন্য চ্যাটবট বার্তা এবং প্রাসঙ্গিক তথ্য পাঠানো হতে পারে। সাইন ইন করা ব্যবহারকারী নিজের ড্যাশবোর্ড বা ইতিহাস সম্পর্কে জিজ্ঞাসা করলে তার সাম্প্রতিক প্রেডিকশন বা ট্র্যাকার রেকর্ডের সীমিত সারাংশ পাঠানো হতে পারে। অনুমোদিত স্টাফের ক্ষেত্রে শুধু পরিচয়বিহীন সামগ্রিক সংখ্যা পাঠানো হয়; ব্যবহারকারীর নাম, যোগাযোগের তথ্য, ছবি বা ব্যক্তিগত রোগীর রেকর্ড নয়।",
    // priv.third_neon
    "priv.third_neon": "Neon PostgreSQL — প্রোডাকশন ডেটাবেস হোস্ট করে।",
    // priv.third_party
    "priv.third_party": "থার্ড-পার্টি সার্ভিস",
    // priv.third_render
    "priv.third_render": "Render — অ্যাপ্লিকেশন হোস্ট করে।",
    // priv.title
    "priv.title": "প্রাইভেসি পলিসি ও মেডিকেল দাবিত্যাগ",
  });
})();
