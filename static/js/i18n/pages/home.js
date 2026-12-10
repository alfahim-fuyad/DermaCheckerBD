/* DermaCheckerBD — বাংলা অনুবাদ: Home
 * ফাইল: static/js/i18n/pages/home.js
 * প্রিফিক্স: home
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
    // home.cap
    "home.cap.image.desc": "বিশ্লেষণের আগে ঝাপসা, আলো, ফ্রেমিং এবং ত্বকের ছবির উপযোগিতা যাচাই করে।",
    "home.cap.image.title": "ছবির মান যাচাই",
    "home.cap.multi.desc": "একই ত্বকের দাগের একাধিক ছবি দিয়ে ফলাফলের অমিল সম্পর্কে সতর্কতা পান।",
    "home.cap.multi.title": "একাধিক ছবি তুলনা",
    "home.cap.privacy.desc": "আপনি নিজে শেয়ার না করলে ছবির ডেটা চ্যাটবট সেবায় পাঠানো হয় না।",
    "home.cap.privacy.title": "গোপনীয়তা-সচেতন নকশা",
    "home.cap.stability.desc": "ছবির সামান্য পরিবর্তনে ফলাফল তুলনা করে। স্থিতিশীলতা মানেই সঠিকতা নয়।",
    "home.cap.stability.title": "ফলাফলের স্থিতিশীলতা",
    // home.capabilities
    "home.capabilities.eyebrow": "ক্ষমতা",
    "home.capabilities.subtitle": "আমরা প্রতিটি প্রেডিকশনে সীমাবদ্ধতা প্রকাশ করি। কোনো জাল অ্যাকিউরেসি সংখ্যা নেই, কোনো মেডিকেল এনডোর্সমেন্ট নেই।",
    "home.capabilities.title": "দায়িত্বশীল, স্বচ্ছ AI-এর জন্য তৈরি",
    // home.demo
    "home.demo.eyebrow": "ইন্টারঅ্যাকটিভ নমুনা",
    "home.demo.note": "নমুনা ফলাফল। এটি চিকিৎসা-সংক্রান্ত বাস্তব বিশ্লেষণ নয়।",
    "home.demo.quality": "ছবির মান",
    "home.demo.stability": "স্থিতিশীলতা (মিল)",
    "home.demo.subtitle": "শুধু নমুনা—এটি কোনো বাস্তব বিশ্লেষণ নয়।",
    "home.demo.title": "ফলাফল দেখতে এমন হতে পারে",
    "home.demo.top_class": "প্রধান শ্রেণি (নমুনা)",
    // home.demo_label
    "home.demo_label": "ডেমো · সরাসরি স্ক্যান নয়",
    // home.faq
    "home.faq.a1": "সর্বোচ্চ ১০ MB-এর JPG, PNG ও WEBP ছবি। ভালো আলোতে দাগটি মাঝখানে রেখে কাছ থেকে ছবি তুলুন। ছবি ঝাপসা, অন্ধকার বা বাঁকা হলে স্মার্ট ফটো গাইড সতর্ক করবে।",
    "home.faq.a2": "এটি মডেলের সবচেয়ে সম্ভাব্য শ্রেণির জন্য সর্বোচ্চ সফটম্যাক্স মান। মান বেশি হলেও সেটি চিকিৎসাগত সঠিকতার নিশ্চয়তা নয়। প্রতিটি ফলাফল যাচাইহীন তথ্য হিসেবে বিবেচনা করুন।",
    "home.faq.a3": "না। চ্যাটবট কেবল লেখা পায়। ছবিগুলো Django ব্যাকএন্ডে বিশ্লেষিত হয়; আপনি স্পষ্টভাবে ফলাফলের সারাংশ শেয়ার না করলে Gemini API-তে পাঠানো হয় না।",
    "home.faq.a4_detail": "এটি ব্যবহারকারীদের AI-তৈরি ত্বকের ক্ষতের পূর্বাভাস বুঝতে এবং যেসব ক্ষেত্রে দ্রুত চিকিৎসা পর্যালোচনা দরকার হতে পারে সেগুলো গুছিয়ে রাখতে সাহায্য করে। এসব পূর্বাভাস অগ্রাধিকারভিত্তিক রিভিউয়ের জন্য কেস চিহ্নিত করতে সহায়তা করতে পারে, তবে এগুলো নিশ্চিত রোগনির্ণয় নয় এবং রোগীর প্রকৃত চিকিৎসাগত জরুরি অবস্থা বা চিকিৎসার প্রয়োজন নির্ধারণ করতে পারে না।",
    "home.faq.a4_important": "গুরুত্বপূর্ণ:",
    "home.faq.a4_intro": "না। DermaCheckerBD একটি AI-চালিত ত্বকের ক্ষত বিশ্লেষণ প্রোটোটাইপ, যা প্রাথমিক পূর্বাভাস দিতে এবং মেডিকেল রিভিউয়ের অগ্রাধিকার নির্ধারণে সহায়তার জন্য তৈরি।",
    "home.faq.a4_safety": "DermaCheckerBD একজন যোগ্য চর্মরোগ বিশেষজ্ঞ, পেশাদার চিকিৎসা পরামর্শ বা ক্লিনিক্যাল মূল্যায়নের বিকল্প নয়। ত্বকের কোনো ক্ষত পরিবর্তিত হলে, রক্তপাত হলে বা উদ্বেগ জাগালে—AI পূর্বাভাস যাই হোক—দ্রুত চিকিৎসা নিন।",
    "home.faq.eyebrow": "প্রশ্নোত্তর",
    "home.faq.q1": "কোন ধরনের ছবি আপলোড করা যাবে?",
    "home.faq.q2": "আস্থার স্কোরের অর্থ কী?",
    "home.faq.q3": "আমার ছবি কি চ্যাটবটে পাঠানো হয়?",
    "home.faq.q4": "DermaCheckerBD কি ত্বকের ক্যানসার রোগনির্ণয় করতে পারে?",
    "home.faq.title": "সাধারণ প্রশ্ন",
    // home.feature
    "home.feature.chatbot.desc": "সহজ ভাষায় পরিভাষা, আস্থার মান ও সীমাবদ্ধতা ব্যাখ্যা করে। রোগ নির্ণয় করে না।",
    "home.feature.chatbot.title": "Gemini AI সহকারী",
    "home.feature.doctor_panel.desc": "অনুমোদিত ডাক্তার ও প্রশাসকরা ফলো-আপ কেস পর্যালোচনা, কেসের অবস্থা আপডেট এবং সিরিয়াল রিপোর্ট তৈরি করতে পারেন।",
    "home.feature.doctor_panel.link": "ডাক্তার প্যানেল খুলুন",
    "home.feature.doctor_panel.title": "ডাক্তার প্যানেল",
    "home.feature.multi.desc": "একই দাগের বিভিন্ন ছবির ফলাফল তুলনা করে উল্লেখযোগ্য অমিল দেখায়।",
    "home.feature.multi.link": "ছবি তুলনা করুন",
    "home.feature.multi.title": "একাধিক ছবির অমিল",
    "home.feature.photo.desc": "ছবি বিশ্লেষণের আগে ঝাপসা, অন্ধকার বা অতিরিক্ত উজ্জ্বল কি না যাচাই করে এবং নতুন ছবি তোলার পরামর্শ দেয়।",
    "home.feature.photo.link": "ফটো গাইড খুলুন",
    "home.feature.photo.title": "স্মার্ট ফটো গাইড",
    "home.feature.reliability.desc": "ছবির সামান্য পরিবর্তনে ফলাফল মিলিয়ে দেখে—এটি স্থিতিশীলতার ইঙ্গিত, সঠিকতার মাপকাঠি নয়।",
    "home.feature.reliability.link": "নির্ভরযোগ্যতা যাচাই খুলুন",
    "home.feature.reliability.title": "AI নির্ভরযোগ্যতা যাচাই",
    "home.feature.tracker.desc": "তারিখসহ ছবি রাখুন, সময়রেখায় দেখুন এবং পাশাপাশি তুলনা করুন। রেকর্ড শুধু আপনার অ্যাকাউন্টে দেখা যায়।",
    "home.feature.tracker.link": "ট্র্যাকার খুলুন",
    "home.feature.tracker.title": "ত্বকের দাগের ফলো-আপ",
    // home.features
    "home.features.eyebrow": "ফিচার",
    "home.features.subtitle": "সাধারণ ছবি আপলোড ও বিশ্লেষণের বাইরেও ছয়টি কার্যকর সুবিধা।",
    "home.features.title": "ব্যবহারিক সব টুল এক জায়গায়",
    // home.hero_badge
    "home.hero_badge": "এআই-সহায়ক ত্বকের লেসন বিশ্লেষণ",
    // home.hero_cta_how
    "home.hero_cta_how": "যেভাবে কাজ করে দেখুন",
    // home.hero_cta_scan
    "home.hero_cta_scan": "ত্বকের স্ক্যান শুরু করুন",
    // home.hero_lead
    "home.hero_lead": "DermaCheckerBD একটি পরীক্ষামূলক গবেষণা প্রোটোটাইপ যা ইমেজ-কোয়ালিটি চেক, প্রেডিকশন-স্টেবিলিটি বিশ্লেষণ এবং মাল্টি-ইমেজ ডিসএগ্রিমেন্ট ডিটেকশন একত্রিত করে। এটি কোনো চিকিৎসা রোগনির্ণয় নয় এবং এটি ডার্মাটোলজিস্টের বিকল্প নয়।",
    // home.hero_privacy
    "home.hero_privacy": "গোপনীয়তা-সচেতন · ডিফল্টভাবে ছবি তৃতীয় পক্ষের AI-তে পাঠানো হয় না",
    // home.hero_title
    "home.hero_title": "আপনার ত্বক বোঝার একটি স্মার্ট উপায় —",
    // home.hero_title_accent
    "home.hero_title_accent": "আপনার ত্বক বুঝুন",
    // home.how
    "home.how.cta": "আপলোড চেষ্টা করুন",
    "home.how.eyebrow": "ওয়ার্কফ্লো",
    "home.how.step1.desc": "ড্র্যাগ-অ্যান্ড-ড্রপ বা পিক করুন একটি পরিষ্কার JPG/PNG/WEBP ছবি। মোবাইলে ক্যামেরা ক্যাপচার সাপোর্টেড।",
    "home.how.step1.title": "ত্বকের লেসনের ছবি আপলোড করুন",
    "home.how.step2.desc": "আমরা ইমেজ কোয়ালিটি চেক করি এবং হালকা ট্রান্সফর্ম জুড়ে প্রেডিকশন চালাই ইনস্টেবিলিটি দেখাতে।",
    "home.how.step2.title": "কোয়ালিটি + স্টেবিলিটি বিশ্লেষণ",
    "home.how.step3.desc": "প্রেডিক্টেড ক্লাস, কনফিডেন্স, স্টেবিলিটি ফ্ল্যাগ এবং ফলাফলের সীমাবদ্ধতা দেখুন।",
    "home.how.step3.title": "পরীক্ষামূলক ফলাফল পর্যালোচনা করুন",
    "home.how.subtitle": "তিনটি ছোট ধাপ। প্রতিটি ধাপে ইউজারকে জানানো হয় মডেল কী করতে পারে এবং কী পারে না।",
    "home.how.title": "যেভাবে কাজ করে",
    // home.responsible
    "home.responsible.eyebrow": "দায়িত্বশীল AI",
    "home.responsible.p1": "DermaCheckerBD একটি পরীক্ষামূলক গবেষণা প্রোটোটাইপ। এটি চিকিৎসা-যন্ত্র নয়, ক্লিনিক্যালভাবে যাচাইকৃত নয় এবং চর্মরোগ বিশেষজ্ঞের মূল্যায়নের বিকল্প নয়।",
    "home.responsible.p2": "আস্থার মান বেশি হলেও মডেল ভুল করতে পারে। স্থিতিশীলতা ও একাধিক ছবির মিল মডেলের আচরণ বোঝায়, ফলাফল চিকিৎসাগতভাবে সঠিক কি না তা নয়। দাগে পরিবর্তন, রক্তপাত, বৃদ্ধি বা অন্য উদ্বেগ থাকলে দ্রুত চর্মরোগ বিশেষজ্ঞের পরামর্শ নিন।",
    "home.responsible.title": "এই প্রোটোটাইপ কী—আর কী নয়",
    // home.scan_analyzing
    "home.scan_analyzing": "ছবি বিশ্লেষণ",
    // home.scan_quality
    "home.scan_quality": "ছবির মান যাচাই",
    // home.scan_reliability
    "home.scan_reliability": "নির্ভরযোগ্যতা যাচাই",
  });
})();
