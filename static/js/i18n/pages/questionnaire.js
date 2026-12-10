/* DermaCheckerBD — বাংলা অনুবাদ: Self-Check Questionnaire
 * ফাইল: static/js/i18n/pages/questionnaire.js
 * প্রিফিক্স: q, risk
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
    // q.abcde_rule
    "q.abcde_rule": "ABCDE রুল",
    // q.analyze_image
    "q.analyze_image": "একটি ছবি বিশ্লেষণ করুন",
    // q.concern
    "q.concern": "উদ্বেগ:",
    // q.disclaimer
    "q.disclaimer": "গুরুত্বপূর্ণ: এই চেকার স্কিন ক্যান্সার বাদ দিতে পারে না। প্রতিটি প্রশ্নে \"না\" উত্তর দেওয়া গ্যারান্টি করে না যে লেসন বেনাইন। আপনি যদি কোনো কারণে উদ্বিগ্ন হন — একজন ডার্মাটোলজিস্টের সাথে পরামর্শ করুন।",
    // q.evaluate
    "q.evaluate": "আমার উত্তর মূল্যায়ন করুন",
    // q.eyebrow
    "q.eyebrow": "সেলফ-অ্যাসেসমেন্ট",
    // q.hint
    "q.hint.asymmetry": "দাগের মাঝখান দিয়ে একটি রেখা কল্পনা করুন। দুই পাশ কি একই রকম?",
    "q.hint.bleeding": "নিজে থেকে রক্তপাত হওয়া একটি সতর্কসংকেত।",
    "q.hint.border": "নিরীহ তিলের সীমানা সাধারণত মসৃণ ও সমান হয়।",
    "q.hint.colour": "নিরীহ তিলে সাধারণত রঙ একরকম থাকে।",
    "q.hint.diameter": "স্কেল দিয়ে মাপুন। বড় দাগে বাড়তি নজর দেওয়া দরকার।",
    "q.hint.evolving": "দাগের পরিবর্তন একটি গুরুত্বপূর্ণ সতর্কসংকেত।",
    "q.hint.new_after_40": "নিরীহ তিলের বেশিরভাগই শৈশব বা কৈশোরে দেখা দেয়।",
    "q.hint.non_healing": "ত্বকের ক্যানসারে কখনও এমন ক্ষত হতে পারে যা সহজে সারে না।",
    "q.hint.pain_itch": "নিরীহ তিলে সাধারণত ব্যথা বা চুলকানি থাকে না।",
    "q.hint.ugly_duckling": "একই ব্যক্তির তিলগুলো সাধারণত দেখতে কাছাকাছি হয়।",
    // q.label
    "q.label.asymmetry": "অসমতা",
    "q.label.bleeding": "রক্তপাত / ক্ষরণ",
    "q.label.border": "সীমানার অনিয়ম",
    "q.label.colour": "রঙের ভিন্নতা",
    "q.label.diameter": "ব্যাস",
    "q.label.evolving": "পরিবর্তন",
    "q.label.new_after_40": "৪০ বছরের পর নতুন দাগ",
    "q.label.non_healing": "না-সারা ক্ষত",
    "q.label.pain_itch": "ব্যথা / চুলকানি",
    "q.label.ugly_duckling": "অন্য তিল থেকে আলাদা",
    // q.no
    "q.no": "না",
    // q.on_abcde
    "q.on_abcde": "ABCDE + আগলি ডাকলিং প্রশ্নে",
    // q.print_result
    "q.print_result": "ফলাফল প্রিন্ট করুন",
    // q.question
    "q.question.asymmetry": "দাগটির এক পাশ কি অন্য পাশের তুলনায় স্পষ্টভাবে আলাদা (আকৃতি বা রঙে)?",
    "q.question.bleeding": "আঁচড় বা আঘাত ছাড়াই কি দাগটি থেকে রক্ত, তরল বা খোসা হয়েছে?",
    "q.question.border": "দাগের কিনারা কি অনিয়মিত, খাঁজকাটা, ঢেউখেলানো বা অস্পষ্ট?",
    "q.question.colour": "দাগটিতে কি একাধিক রঙ বা আভা আছে (বাদামি, কালো, লাল, সাদা বা নীল)?",
    "q.question.diameter": "দাগটি কি ৬ মিমির বেশি (পেন্সিলের রাবারের প্রায় সমান)?",
    "q.question.evolving": "গত কয়েক সপ্তাহ বা মাসে দাগটির আকার, আকৃতি, রঙ বা উঁচু-নিচু ভাব কি বদলেছে?",
    "q.question.new_after_40": "৪০ বছর বয়সের পর কি এই নতুন দাগটি দেখা দিয়েছে?",
    "q.question.non_healing": "দাগের ওপর কোনো ক্ষত কি ৩ সপ্তাহের বেশি সময়েও সারেনি?",
    "q.question.pain_itch": "দাগটিতে কি দীর্ঘস্থায়ী ব্যথা, স্পর্শকাতরতা বা চুলকানি আছে?",
    "q.question.ugly_duckling": "দাগটি কি আপনার অন্য সব তিলের তুলনায় চোখে পড়ার মতো আলাদা?",
    // q.read_info
    "q.read_info": "অবস্থার তথ্য পড়ুন",
    // q.recommendations
    "q.recommendations": "সুপারিশ",
    // q.red_flag
    "q.red_flag": "রেড ফ্ল্যাগ",
    // q.red_flag_triggered
    "q.red_flag_triggered": "টি রেড ফ্ল্যাগ ট্রিগার হয়েছে",
    // q.result
    "q.result": "ফলাফল",
    // q.scored
    "q.scored": "স্কোর",
    // q.subtitle
    "q.subtitle": "আপনি যে লেসন নিয়ে উদ্বিগ্ন সে সম্পর্কে সততার সাথে উত্তর দিন। প্রশ্নাবলী ডার্মাটোলজি-স্ট্যান্ডার্ড ABCDE রুল প্লাস আগলি ডাকলিং সাইন এবং রেড-ফ্ল্যাগ লক্ষণ ব্যবহার করে। এটি একটি শিক্ষামূলক সহায়ক — রোগনির্ণয় নয়।",
    // q.title
    "q.title": "ত্বকের সতর্ক লক্ষণ চেকার",
    // q.unsure
    "q.unsure": "অনিশ্চিত",
    // q.yes
    "q.yes": "হ্যাঁ",
    // risk.high
    "risk.high": "উচ্চ",
    // risk.low
    "risk.low": "কম",
    // risk.moderate
    "risk.moderate": "মাঝারি",
    // risk.unknown
    "risk.unknown": "অজানা",
  });
})();
