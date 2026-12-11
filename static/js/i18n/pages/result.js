/* DermaCheckerBD — বাংলা অনুবাদ: Prediction Result
 * ফাইল: static/js/i18n/pages/result.js
 * প্রিফিক্স: result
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
    // result.agreement_aria
    "result.agreement_aria": "ট্রান্সফর্ম করা ছবিগুলোতে চুক্তি",
    // result.agreement_variants
    "result.agreement_variants": "পরিবর্তিত ছবিগুলোর মধ্যে মিল",
    // result.analyze_another
    "result.analyze_another": "আরেকটি ছবি বিশ্লেষণ করুন",
    // result.capture_checks
    "result.capture_checks": "ইমেজ হিউরিস্টিক অনুযায়ী ক্যাপচার চেক",
    // result.class_changes
    "result.class_changes": "শ্রেণি পরিবর্তন",
    // result.compare_images
    "result.compare_images": "ছবি তুলনা করুন",
    // result.confidence_note
    "result.confidence_note": "এটি মডেলের সর্বোচ্চ সফটম্যাক্স আউটপুট, ফলাফল সঠিক হওয়ার প্রবাবিলিটি নয়।",
    // result.consistency_transforms
    "result.consistency_transforms": "হালকা ইমেজ ট্রান্সফর্মেশন জুড়ে সামঞ্জস্য",
    // result.consistent_note
    "result.consistent_note": "এই পরীক্ষাগুলোতে প্রধান শ্রেণির ফল একই ছিল।",
    // result.delete
    "result.delete": "ডিলিট",
    // result.disease_details
    "result.disease_details": "রোগের তথ্য ও যত্নের নির্দেশিকা",
    // result.download_pdf
    "result.download_pdf": "পিডিএফ ডাউনলোড",
    // result.eyebrow
    "result.eyebrow": "সংরক্ষিত বিশ্লেষণ",
    // result.image_quality
    "result.image_quality": "ইমেজ কোয়ালিটি",
    // result.important_limitations
    "result.important_limitations": "গুরুত্বপূর্ণ সতর্কতা",
    // result.inference_backend
    "result.inference_backend": "ইনফারেন্স ব্যাকএন্ড",
    // result.input_check
    "result.input_check": "ইনপুট চেক",
    // result.limitations_body
    "result.limitations_body": "এই পরীক্ষামূলক গবেষণা প্রোটোটাইপ কোনো চিকিৎসা ডায়াগনস্টিক টুল নয়। কনফিডেন্স এবং স্টেবিলিটি উচ্চ হলেও মডেল ভুল হতে পারে। মূল্যায়নের জন্য একজন যোগ্য ডার্মাটোলজিস্টের সাথে পরামর্শ করুন। কোনো লেসন পরিবর্তিত হচ্ছে, রক্তপাত করছে, বড় হচ্ছে, বা ব্যথা হলে এই ফলাফলের উপর নির্ভর করে পেশাদার যত্ন বিলম্বিত করবেন না।",
    // result.limitations_p1
    "result.limitations_p1": "এই পরীক্ষামূলক গবেষণা-প্রোটোটাইপ কোনো চিকিৎসা-নির্ণয় যন্ত্র নয়। আস্থা ও স্থিতিশীলতার মান বেশি হলেও মডেল ভুল করতে পারে।",
    // result.limitations_p2
    "result.limitations_p2": "মূল্যায়নের জন্য যোগ্য চর্মরোগ বিশেষজ্ঞের পরামর্শ নিন। কোনো দাগ বদলালে, রক্তপাত করলে, বড় হলে বা ব্যথা করলে এই ফলাফলের কারণে চিকিৎসা নিতে দেরি করবেন না।",
    // result.low_confidence_recommendation
    "result.low_confidence_recommendation": "এই পরীক্ষামূলক প্রেডিকশন নিশ্চিত রোগনির্ণয় নয়। যোগ্য চর্মরোগ বিশেষজ্ঞের পরামর্শ নিন; দাগটি মূল্যায়নে চিকিৎসক ডার্মোস্কোপি বা অন্য পরীক্ষার সুপারিশ করতে পারেন।",
    // result.low_confidence_title
    "result.low_confidence_title": "মডেলের আস্থার মান কম",
    // result.model_category
    "result.model_category": "মডেল ক্যাটাগরি:",
    // result.model_confidence
    "result.model_confidence": "মডেল কনফিডেন্স",
    // result.model_output
    "result.model_output": "মডেল আউটপুট",
    // result.next_steps_aria
    "result.next_steps_aria": "পরবর্তী পদক্ষেপ",
    // result.no_probs
    "result.no_probs": "এই ফলাফলের জন্য প্রতি-ক্লাস প্রবাবিলিটি মান সংরক্ষিত হয়নি।",
    // result.no_variants
    "result.no_variants": "পরিবর্তিত ছবিতে স্কোর করা যায়নি, তাই স্থিতিশীলতার হিসাব পাওয়া যায়নি।",
    // result.original_confidence
    "result.original_confidence": "মূল ছবির আস্থার মান",
    // result.original_image
    "result.original_image": "আসল ছবি",
    // result.prediction_stability
    "result.prediction_stability": "প্রেডিকশন স্টেবিলিটি",
    // result.print
    "result.print": "প্রিন্ট",
    // result.private_image
    "result.private_image": "ব্যক্তিগত বিশ্লেষণ ছবি",
    // result.probability_aria
    "result.probability_aria": "{{code}} মডেল আউটপুট",
    // result.quality_attention
    "result.quality_attention": "ছবিতে মনোযোগ দরকার",
    // result.quality_attention_status
    "result.quality_attention_status": "ছবির কিছু যাচাইয়ে মনোযোগ দরকার",
    // result.quality_caption
    "result.quality_caption": "ছবির বৈশিষ্ট্যভিত্তিক যাচাই",
    // result.quality_footnote
    "result.quality_footnote": "এই স্কোরটি একটি আনুমানিক মান; চিকিৎসাগত উপযোগিতার সনদ নয়।",
    // result.quality_passed
    "result.quality_passed": "কোয়ালিটি চেক পাস",
    // result.quality_passed_status
    "result.quality_passed_status": "ছবির নির্ধারিত যাচাইগুলো পাস করেছে",
    // result.quality_score
    "result.quality_score": "ছবির মানের স্কোর {{score}}/১০০",
    // result.quality_title
    "result.quality_title": "ছবির মান",
    // result.reference
    "result.reference": "রেফারেন্স",
    // result.reliability_check
    "result.reliability_check": "নির্ভরযোগ্যতা যাচাই",
    // result.seven_class_probs
    "result.seven_class_probs": "সাত-ক্লাস প্রবাবিলিটি",
    // result.single_image
    "result.single_image": "একক ছবি",
    // result.stability_caption
    "result.stability_caption": "ছবির সামান্য পরিবর্তনে ফলাফলের সামঞ্জস্য",
    // result.stability_footnote
    "result.stability_footnote": "চুক্তি মডেল স্টেবিলিটি বর্ণনা করে, অ্যাকিউরেসি বা মেডিকেল সঠিকতা নয়।",
    // result.stability_title
    "result.stability_title": "ফলাফলের স্থিতিশীলতা",
    // result.stable
    "result.stable": "স্থিতিশীল",
    // result.title
    "result.title": "প্রেডিকশন ফলাফল",
    // result.transforms_changed
    "result.transforms_changed": "যে পরিবর্তনে প্রধান শ্রেণি বদলেছে",
    // result.unstable
    "result.unstable": "অস্থিতিশীল",
    // result.variants_tested
    "result.variants_tested": "পরীক্ষিত পরিবর্তিত ছবি",
  });
})();
