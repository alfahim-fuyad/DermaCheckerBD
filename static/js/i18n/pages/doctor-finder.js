(function () {
  'use strict';

  window.DERMA_TRANSLATIONS = window.DERMA_TRANSLATIONS || { bn: {}, en: {} };
  window.DERMA_TRANSLATIONS.bn = window.DERMA_TRANSLATIONS.bn || {};
  window.DERMA_TRANSLATIONS.en = window.DERMA_TRANSLATIONS.en || {};

  Object.assign(window.DERMA_TRANSLATIONS.bn, {

    "docs.attribution": "মানচিত্রের উৎস",

    "docs.badge_clinic": "ক্লিনিক",

    "docs.badge_dermatologist": "চর্মরোগ বিশেষজ্ঞ",

    "docs.badge_hospital": "হাসপাতাল",

    "docs.confirm_specialty": "চর্মরোগ সেবা থাকার বিষয়টি ফোনে নিশ্চিত করুন।",

    "docs.dermatologist_only": "শুধুমাত্র চর্মরোগ বিশেষজ্ঞ",

    "docs.disclaimer": "<strong>গুরুত্বপূর্ণ:</strong> কোনো হাসপাতাল তালিকাভুক্ত থাকলেই তাতে চর্মরোগ সেবা আছে বলে নিশ্চিত নয়। ফোন নম্বর ও ঠিকানা OpenStreetMap থেকে আসে, পুরোনো হতে পারে — নিশ্চিত হতে আগে ফোন করুন।",

    "docs.distance_unknown": "দূরত্ব জানা নেই",

    "docs.error_generic": "সার্চ ব্যর্থ হয়েছে।",

    "docs.error_invalid_input": "সার্চের প্যারামিটার সঠিক নয়।",

    "docs.error_invalid_request": "অনুরোধটি সঠিক নয়।",

    "docs.error_missing_coords": "কোঅর্ডিনেট দেওয়া হয়নি।",

    "docs.error_missing_query": "অনুগ্রহ করে একটি স্থানের নাম লিখুন।",

    "docs.error_not_configured": "সার্ভারে Geoapify API key সেট করা নেই।",

    "docs.error_timeout": "লোকেশন সার্ভিস অনেক সময় নিচ্ছে। আবার চেষ্টা করুন।",

    "docs.error_upstream": "লোকেশন সার্ভিসে সমস্যা হয়েছে।",

    "docs.eyebrow": "কাছাকাছি মেডিকেল সেবা",

    "docs.found": "{{count}}টি চিকিৎসা সেবা {{radius}} কিমির মধ্যে পাওয়া গেছে।",

    "docs.geo_denied": "লোকেশন অনুমতি প্রত্যাখ্যান করা হয়েছে। ম্যানুয়াল সার্চ ব্যবহার করুন।",

    "docs.geo_error": "লোকেশন আনতে সমস্যা হয়েছে। ম্যানুয়াল সার্চ ব্যবহার করুন।",

    "docs.geocoding": "খোঁজা হচ্ছে…",

    "docs.how_1": "আপনার ব্রাউজার লোকেশন অনুমতি চায়। আমরা কখনো সার্ভার-সাইডে আপনার কোঅর্ডিনেট দেখি না।",

    "docs.how_2": "OpenStreetMap-এর Geoapify Places API-তে হাসপাতাল, ক্লিনিক বা চর্মরোগ বিশেষজ্ঞ হিসেবে চিহ্নিত সেবা খোঁজা হয়।",

    "docs.how_3": "দূরত্ব অনুযায়ী সাজানো সর্বোচ্চ {{max}}টি ফলাফল দেখানো হয়। নাম, রেটিং বা অ্যাপয়েন্টমেন্টের তথ্য বানিয়ে দেখানো হয় না।",

    "docs.how_4": "লোকেশন অ্যাক্সেস অস্বীকার করলে, একটি শহর বা এলাকার নাম টাইপ করুন — আমরা Nominatim-এর মাধ্যমে জিওকোড করি।",

    "docs.how_works": "এটি যেভাবে কাজ করে",

    "docs.km_away": "{{distance}} কিমি দূরে",

    "docs.loading": "লোড হচ্ছে…",

    "docs.location_placeholder": "অথবা শহর / এলাকার নাম লিখুন (যেমন ঢাকা, চট্টগ্রাম)",

    "docs.m_away": "{{metres}} মি দূরে",

    "docs.manual_search_aria": "এলাকা লিখে খুঁজুন",

    "docs.manual_search_ph": "অথবা একটি শহর / এলাকা টাইপ করুন (যেমন ঢাকা, চট্টগ্রাম)",

    "docs.map_aria": "কাছাকাছি চিকিৎসা সেবার ইন্টারঅ্যাকটিভ মানচিত্র",

    "docs.map_not_configured": "Geoapify API key সেট না করা পর্যন্ত মানচিত্র ও অনুসন্ধান চালু হবে না।",

    "docs.map_unavailable": "মানচিত্র লোড হয়নি। তবে অনুসন্ধানের ফল নিচে দেখানো হবে।",

    "docs.no_geolocation": "আপনার ব্রাউজারে জিওলোকেশন সাপোর্ট নেই।",

    "docs.no_match": "এই নামের কোনো স্থান পাওয়া যায়নি। আরও নির্দিষ্ট নাম লিখুন।",

    "docs.no_results": "কোনো ফলাফল নেই।",

    "docs.no_search": "এখনো কোনো সার্চ করা হয়নি।",

    "docs.none_found": "{{radius}} কিমির মধ্যে কোনো চিকিৎসা সেবা পাওয়া যায়নি। কাছের বড় কোনো শহরে খুঁজে দেখুন।",

    "docs.not_configured_body": "সার্ভারের পরিবেশে GEOAPIFY_API_KEY যোগ না হওয়া পর্যন্ত সার্চ বন্ধ থাকবে। সেটআপের নির্দেশনার জন্য README দেখুন।",

    "docs.not_configured_title": "Geoapify API key সেট করা নেই।",

    "docs.open_directions": "Google Maps-এ যাওয়ার দিকনির্দেশ খুলুন",

    "docs.radius_label": "অনুসন্ধান ব্যাসার্ধ",

    "docs.ready": "প্রস্তুত। \"আমার লোকেশন ব্যবহার করুন\" ক্লিক করুন বা শহরের নাম লিখুন।",

    "docs.requesting_location": "লোকেশন অনুমতি চাওয়া হচ্ছে…",

    "docs.results": "ফলাফল",

    "docs.retry": "আবার চেষ্টা করুন",

    "docs.scanning": "স্ক্যান হচ্ছে…",

    "docs.search": "সার্চ",

    "docs.search_error": "খোঁজার সময় সমস্যা হয়েছে। কিছুক্ষণ পর আবার চেষ্টা করুন।",

    "docs.search_failed": "খোঁজা যায়নি। আবার চেষ্টা করুন।",

    "docs.searching": "কাছাকাছি {{radius}} কিমির মধ্যে চিকিৎসা সেবা খোঁজা হচ্ছে…",

    "docs.subtitle": "আপনার ডিভাইস লোকেশন (অনুমতি সহ) ব্যবহার করুন অথবা একটি শহর/এলাকা টাইপ করে {{radius}} কিমির মধ্যে মেডিকেল ফ্যাসিলিটি সার্চ করুন। ফলাফল OpenStreetMap থেকে Overpass API-এর মাধ্যমে আসে — কোনো জাল ডাক্তার, দূরত্ব বা রেটিং নেই।",

    "docs.title": "কাছাকাছি ডার্মাটোলজিস্ট ও হাসপাতাল খুঁজুন",

    "docs.type.clinic": "ক্লিনিক",
    "docs.type.dermatologist": "চর্মরোগ বিশেষজ্ঞ",
    "docs.type.doctor": "চিকিৎসক",
    "docs.type.facility": "চিকিৎসা কেন্দ্র",
    "docs.type.hospital": "হাসপাতাল",

    "docs.unnamed_facility": "নামবিহীন চিকিৎসা কেন্দ্র",

    "docs.use_my_location": "আমার লোকেশন ব্যবহার করুন",

    "docs.website": "ওয়েবসাইট",

    "docs.your_location": "আপনার অবস্থান",
  });
})();
