/* DermaCheckerBD — বাংলা অনুবাদ: Doctor Finder
 * ফাইল: static/js/i18n/pages/doctor-finder.js
 * প্রিফিক্স: docs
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
    // docs.attribution
    "docs.attribution": "মানচিত্রের উৎস",
    // docs.badge_clinic
    "docs.badge_clinic": "ক্লিনিক",
    // docs.badge_dermatologist
    "docs.badge_dermatologist": "চর্মরোগ বিশেষজ্ঞ",
    // docs.badge_hospital
    "docs.badge_hospital": "হাসপাতাল",
    // docs.confirm_specialty
    "docs.confirm_specialty": "চর্মরোগ সেবা থাকার বিষয়টি ফোনে নিশ্চিত করুন।",
    // docs.dermatologist_only
    "docs.dermatologist_only": "শুধুমাত্র চর্মরোগ বিশেষজ্ঞ",
    // docs.disclaimer (plain text only — translations are set via textContent)
    "docs.disclaimer": "কোনো হাসপাতাল তালিকাভুক্ত থাকলেই তাতে চর্মরোগ সেবা আছে বলে নিশ্চিত নয়। ফোন নম্বর ও ঠিকানা OpenStreetMap থেকে আসে, পুরোনো হতে পারে — নিশ্চিত হতে আগে ফোন করুন।",
    // docs.disclaimer_label (bold part, its own element)
    "docs.disclaimer_label": "গুরুত্বপূর্ণ:",
    // docs.distance_unknown
    "docs.distance_unknown": "দূরত্ব জানা নেই",
    // docs.error_generic
    "docs.error_generic": "সার্চ ব্যর্থ হয়েছে।",
    // docs.error_invalid_input
    "docs.error_invalid_input": "সার্চের প্যারামিটার সঠিক নয়।",
    // docs.error_invalid_request
    "docs.error_invalid_request": "অনুরোধটি সঠিক নয়।",
    // docs.error_missing_coords
    "docs.error_missing_coords": "কোঅর্ডিনেট দেওয়া হয়নি।",
    // docs.error_missing_query
    "docs.error_missing_query": "অনুগ্রহ করে একটি স্থানের নাম লিখুন।",
    // docs.error_not_configured
    "docs.error_not_configured": "সার্ভারে Geoapify API key সেট করা নেই।",
    // docs.error_timeout
    "docs.error_timeout": "লোকেশন সার্ভিস অনেক সময় নিচ্ছে। আবার চেষ্টা করুন।",
    // docs.error_upstream
    "docs.error_upstream": "লোকেশন সার্ভিসে সমস্যা হয়েছে।",
    // docs.eyebrow
    "docs.eyebrow": "কাছাকাছি মেডিকেল সেবা",
    // docs.found
    "docs.found": "{{count}}টি চিকিৎসা সেবা {{radius}} কিমির মধ্যে পাওয়া গেছে।",
    // docs.geo_denied
    "docs.geo_denied": "লোকেশন অনুমতি প্রত্যাখ্যান করা হয়েছে। ম্যানুয়াল সার্চ ব্যবহার করুন।",
    // docs.geo_error
    "docs.geo_error": "লোকেশন আনতে সমস্যা হয়েছে। ম্যানুয়াল সার্চ ব্যবহার করুন।",
    // docs.geocoding
    "docs.geocoding": "খোঁজা হচ্ছে…",
    // docs.how_1
    "docs.how_1": "আপনার ব্রাউজার লোকেশন অনুমতি চায়। আমরা কখনো সার্ভার-সাইডে আপনার কোঅর্ডিনেট দেখি না।",
    // docs.how_2
    "docs.how_2": "OpenStreetMap-এর Geoapify Places API-তে হাসপাতাল, ক্লিনিক বা চর্মরোগ বিশেষজ্ঞ হিসেবে চিহ্নিত সেবা খোঁজা হয়।",
    // docs.how_3
    "docs.how_3": "দূরত্ব অনুযায়ী সাজানো সর্বোচ্চ {{max}}টি ফলাফল দেখানো হয়। নাম, রেটিং বা অ্যাপয়েন্টমেন্টের তথ্য বানিয়ে দেখানো হয় না।",
    // docs.how_4
    "docs.how_4": "লোকেশন অ্যাক্সেস অস্বীকার করলে, একটি শহর বা এলাকার নাম টাইপ করুন — আমরা Nominatim-এর মাধ্যমে জিওকোড করি।",
    // docs.how_works
    "docs.how_works": "এটি যেভাবে কাজ করে",
    // docs.km_away
    "docs.km_away": "{{distance}} কিমি দূরে",
    // docs.loading
    "docs.loading": "লোড হচ্ছে…",
    // docs.location_placeholder
    "docs.location_placeholder": "অথবা শহর / এলাকার নাম লিখুন (যেমন ঢাকা, চট্টগ্রাম)",
    // docs.m_away
    "docs.m_away": "{{metres}} মি দূরে",
    // docs.manual_search_aria
    "docs.manual_search_aria": "এলাকা লিখে খুঁজুন",
    // docs.manual_search_ph
    "docs.manual_search_ph": "অথবা একটি শহর / এলাকা টাইপ করুন (যেমন ঢাকা, চট্টগ্রাম)",
    // docs.map_aria
    "docs.map_aria": "কাছাকাছি চিকিৎসা সেবার ইন্টারঅ্যাকটিভ মানচিত্র",
    // docs.map_not_configured
    "docs.map_not_configured": "Geoapify API key সেট না করা পর্যন্ত মানচিত্র ও অনুসন্ধান চালু হবে না।",
    // docs.map_unavailable
    "docs.map_unavailable": "মানচিত্র লোড হয়নি। তবে অনুসন্ধানের ফল নিচে দেখানো হবে।",
    // docs.no_geolocation
    "docs.no_geolocation": "আপনার ব্রাউজারে জিওলোকেশন সাপোর্ট নেই।",
    // docs.no_match
    "docs.no_match": "এই নামের কোনো স্থান পাওয়া যায়নি। আরও নির্দিষ্ট নাম লিখুন।",
    // docs.no_results
    "docs.no_results": "কোনো ফলাফল নেই।",
    // docs.no_search
    "docs.no_search": "এখনো কোনো সার্চ করা হয়নি।",
    // docs.none_found
    "docs.none_found": "{{radius}} কিমির মধ্যে কোনো চিকিৎসা সেবা পাওয়া যায়নি। কাছের বড় কোনো শহরে খুঁজে দেখুন।",
    // docs.not_configured_body
    "docs.not_configured_body": "সার্ভারের পরিবেশে GEOAPIFY_API_KEY যোগ না হওয়া পর্যন্ত সার্চ বন্ধ থাকবে। সেটআপের নির্দেশনার জন্য README দেখুন।",
    // docs.not_configured_title
    "docs.not_configured_title": "Geoapify API key সেট করা নেই।",
    // docs.open_directions
    "docs.open_directions": "Google Maps-এ যাওয়ার দিকনির্দেশ খুলুন",
    // docs.radius_label
    "docs.radius_label": "অনুসন্ধান ব্যাসার্ধ",
    // docs.ready
    "docs.ready": "প্রস্তুত। \"আমার লোকেশন ব্যবহার করুন\" ক্লিক করুন বা শহরের নাম লিখুন।",
    // docs.requesting_location
    "docs.requesting_location": "লোকেশন অনুমতি চাওয়া হচ্ছে…",
    // docs.results
    "docs.results": "ফলাফল",
    // docs.retry
    "docs.retry": "আবার চেষ্টা করুন",
    // docs.scanning
    "docs.scanning": "স্ক্যান হচ্ছে…",
    // docs.search
    "docs.search": "সার্চ",
    // docs.search_error
    "docs.search_error": "খোঁজার সময় সমস্যা হয়েছে। কিছুক্ষণ পর আবার চেষ্টা করুন।",
    // docs.search_failed
    "docs.search_failed": "খোঁজা যায়নি। আবার চেষ্টা করুন।",
    // docs.searching
    "docs.searching": "কাছাকাছি {{radius}} কিমির মধ্যে চিকিৎসা সেবা খোঁজা হচ্ছে…",
    // docs.subtitle
    "docs.subtitle": "আপনার ডিভাইস লোকেশন (অনুমতি সহ) ব্যবহার করুন অথবা একটি শহর/এলাকা টাইপ করে {{radius}} কিমির মধ্যে মেডিকেল ফ্যাসিলিটি সার্চ করুন। ফলাফল OpenStreetMap থেকে Overpass API-এর মাধ্যমে আসে — কোনো জাল ডাক্তার, দূরত্ব বা রেটিং নেই।",
    // docs.title
    "docs.title": "কাছাকাছি ডার্মাটোলজিস্ট ও হাসপাতাল খুঁজুন",
    // docs.type
    "docs.type.clinic": "ক্লিনিক",
    "docs.type.dermatologist": "চর্মরোগ বিশেষজ্ঞ",
    "docs.type.doctor": "চিকিৎসক",
    "docs.type.facility": "চিকিৎসা কেন্দ্র",
    "docs.type.hospital": "হাসপাতাল",
    // docs.unnamed_facility
    "docs.unnamed_facility": "নামবিহীন চিকিৎসা কেন্দ্র",
    // docs.use_my_location
    "docs.use_my_location": "আমার লোকেশন ব্যবহার করুন",
    // docs.website
    "docs.website": "ওয়েবসাইট",
    // docs.your_location
    "docs.your_location": "আপনার অবস্থান",
  });
})();
