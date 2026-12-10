/* DermaCheckerBD — শেয়ার্ড বাংলা অনুবাদ (common.js)
 *
 * সব পেজে লোড হয় (base.html)। এখানে শুধু গ্লোবাল UI অংশ:
 * navbar, features dropdown, footer, chatbot, aria/common labels,
 * ক্যাটাগরি ও ক্লাসের নাম, quality/server runtime messages,
 * upload/predict widget, overlay, chart labels, placeholder hints।
 *
 * পেজ-নির্দিষ্ট অনুবাদ static/js/i18n/pages/<page>.js ফাইলে আছে —
 * প্রতিটি টেমপ্লেট নিজের ফাইল base.html-এর {% block page_i18n %}-এ লোড করে।
 */
(function () {
  'use strict';

  window.DERMA_TRANSLATIONS = window.DERMA_TRANSLATIONS || { bn: {}, en: {} };
  window.DERMA_TRANSLATIONS.bn = window.DERMA_TRANSLATIONS.bn || {};
  window.DERMA_TRANSLATIONS.en = window.DERMA_TRANSLATIONS.en || {};

  Object.assign(window.DERMA_TRANSLATIONS.bn, {
    // aria.apply_filters
    "aria.apply_filters": "ফিল্টার প্রয়োগ করুন",
    // aria.breadcrumb
    "aria.breadcrumb": "ব্রেডক্রাম্ব",
    // aria.filter_history
    "aria.filter_history": "হিস্ট্রি ফিল্টার করুন",
    // aria.image_preview
    "aria.image_preview": "নির্বাচিত ছবির প্রিভিউ",
    // aria.image_upload_area
    "aria.image_upload_area": "ছবি আপলোড এলাকা",
    // aria.message_input
    "aria.message_input": "বার্তা",
    // aria.remove_photo
    "aria.remove_photo": "ছবি সরান",
    // aria.report_actions
    "aria.report_actions": "রিপোর্ট অ্যাকশন",
    // aria.scan_animation
    "aria.scan_animation": "ডেকোরেটিভ স্ক্যানিং অ্যানিমেশন। কোনো সত্য প্রেডিকশন হচ্ছে না।",
    // category.benign
    "category.benign": "ক্যান্সারবিহীন (বেনাইন)",
    // category.malignant
    "category.malignant": "ক্যান্সারযুক্ত (ম্যালিগন্যান্ট)",
    // category.pre_malignant
    "category.pre_malignant": "ক্যান্সার-পূর্ব অবস্থা",
    // category.unknown
    "category.unknown": "অজানা",
    // chart.activity_aria
    "chart.activity_aria": "৭ দিনের প্রেডিকশন অ্যাক্টিভিটি বার চার্ট",
    // chart.avg_confidence
    "chart.avg_confidence": "গড় কনফিডেন্স",
    // chart.confidence_bin
    "chart.confidence_bin": "কনফিডেন্স বিন",
    // chart.doughnut_aria
    "chart.doughnut_aria": "সাত-শ্রেণির সম্ভাবনার ইন্টারঅ্যাকটিভ ডোনাট চার্ট",
    // chart.observed_accuracy
    "chart.observed_accuracy": "পর্যবেক্ষিত নির্ভুলতা (উদাহরণ)",
    // chart.perfect_calibration
    "chart.perfect_calibration": "নিখুঁত ক্যালিব্রেশন (কর্ণরেখা)",
    // chart.predictions_label
    "chart.predictions_label": "প্রেডিকশন",
    // chart.reliability_aria
    "chart.reliability_aria": "উদাহরণমূলক রিলায়েবিলিটি ডায়াগ্রাম",
    // chatbot.clear
    "chatbot.clear": "কথোপকথন মুছুন",
    // chatbot.close
    "chatbot.close": "বন্ধ করুন",
    // chatbot.error
    "chatbot.error.empty": "একটি প্রশ্ন লিখুন।",
    "chatbot.error.invalid": "অনুরোধের তথ্য সঠিক নয়।",
    "chatbot.error.long": "বার্তাটি অনেক বড় (সর্বোচ্চ ৬০০ অক্ষর)।",
    "chatbot.error.network": "দুঃখিত, এখন সহকারীর সাথে যোগাযোগ করা যাচ্ছে না। কিছুক্ষণ পর আবার চেষ্টা করুন। জরুরি সমস্যার জন্য একজন ডার্মাটোলজিস্টের পরামর্শ নিন।",
    "chatbot.error.unavailable": "দুঃখিত, এখন উত্তর তৈরি করা যাচ্ছে না। জরুরি সমস্যা হলে যোগ্য চিকিৎসকের পরামর্শ নিন।",
    // chatbot.name
    "chatbot.name": "DermaCheckerBD সহকারী",
    // chatbot.no_reply
    "chatbot.no_reply": "(কোনো উত্তর নেই)",
    // chatbot.offline
    "chatbot.offline": "অফলাইন মোড: GEMINI_API_KEY কনফিগার করা নেই। উত্তরগুলো প্রি-রিটেন।",
    // chatbot.open
    "chatbot.open": "DermaCheckerBD সহকারী খুলুন",
    // chatbot.placeholder
    "chatbot.placeholder": "কনফিডেন্স, রিলায়েবিলিটি, ইমেজ কোয়ালিটি সম্পর্কে জিজ্ঞাসা করুন…",
    // chatbot.send
    "chatbot.send": "বার্তা পাঠান",
    // chatbot.status_private
    "chatbot.status_private": "অনলাইন · আপনার ড্যাশবোর্ড",
    // chatbot.status_public
    "chatbot.status_public": "অনলাইন · পাবলিক তথ্য",
    // chatbot.status_staff
    "chatbot.status_staff": "অনলাইন · পরিচয়বিহীন সামগ্রিক তথ্য",
    // chatbot.welcome_private
    "chatbot.welcome_private": "হাই! আমি সাধারণ প্রশ্ন, সাইটের তথ্য এবং আপনার নিজের ড্যাশবোর্ড ও সাম্প্রতিক ইতিহাসের সারাংশ দিতে পারি। আমি অন্য কারও রেকর্ড দেখি না এবং রোগনির্ণয় করি না।",
    // chatbot.welcome_public
    "chatbot.welcome_public": "হাই! আমি সাধারণ প্রশ্ন ও এই সাইটের পাবলিক তথ্য নিয়ে উত্তর দিতে পারি। আপনার ড্যাশবোর্ড জানতে সাইন ইন করুন। আমি রোগনির্ণয় করি না।",
    // chatbot.welcome_staff
    "chatbot.welcome_staff": "হাই! আমি পরিচয়বিহীন সামগ্রিক সংখ্যা ও সাইটের পাবলিক তথ্য দিতে পারি। ব্যবহারকারীর নাম বা কারও ব্যক্তিগত রেকর্ড আমার কাছে নেই।",
    // class-name.akiec
    "class-name.akiec": "অ্যাকটিনিক কেরাটোসিস / বোয়েন রোগ",
    // class-name.bcc
    "class-name.bcc": "বেসাল সেল কার্সিনোমা",
    // class-name.bkl
    "class-name.bkl": "বেনাইন কেরাটোসিস-সদৃশ ক্ষত",
    // class-name.df
    "class-name.df": "ডার্মাটোফাইব্রোমা",
    // class-name.mel
    "class-name.mel": "মেলানোমা",
    // class-name.nv
    "class-name.nv": "মেলানোসাইটিক তিল",
    // class-name.vasc
    "class-name.vasc": "রক্তনালিসংক্রান্ত ক্ষত",
    // common.back
    "common.back": "পেছনে",
    // common.cancel
    "common.cancel": "বাতিল",
    // common.clear
    "common.clear": "মুছুন",
    // common.delete
    "common.delete": "ডিলিট",
    // common.download
    "common.download": "ডাউনলোড",
    // common.filter
    "common.filter": "ফিল্টার",
    // common.loading
    "common.loading": "লোড হচ্ছে…",
    // common.medical_disclaimer_title
    "common.medical_disclaimer_title": "গুরুত্বপূর্ণ",
    // common.no
    "common.no": "না",
    // common.optional
    "common.optional": "(ঐচ্ছিক)",
    // common.print
    "common.print": "প্রিন্ট",
    // common.save
    "common.save": "সংরক্ষণ",
    // common.search
    "common.search": "সার্চ",
    // common.upload_rejected
    "common.upload_rejected": "আপলোড প্রত্যাখ্যাত",
    // common.yes
    "common.yes": "হ্যাঁ",
    // feature.doctor_panel
    "feature.doctor_panel": "ডাক্তার প্যানেল",
    // feature.find_doctors
    "feature.find_doctors": "কাছাকাছি ডাক্তার খুঁজুন",
    // feature.history
    "feature.history": "প্রেডিকশন হিস্ট্রি",
    // feature.library
    "feature.library": "ত্বক স্বাস্থ্য লাইব্রেরি",
    // feature.multi_image
    "feature.multi_image": "একাধিক ছবি তুলনা",
    // feature.photo_guide
    "feature.photo_guide": "স্মার্ট ফটো গাইড",
    // feature.predict
    "feature.predict": "ত্বকের ছবি বিশ্লেষণ",
    // feature.reliability
    "feature.reliability": "প্রেডিকশন রিলায়েবিলিটি",
    // feature.reliability_dashboard
    "feature.reliability_dashboard": "রিলায়েবিলিটি ড্যাশবোর্ড",
    // feature.similar_cases
    "feature.similar_cases": "সমান কেস এক্সপ্লোরার",
    // feature.tracker
    "feature.tracker": "লেসন ফলো-আপ ট্র্যাকার",
    // feature.warning_signs
    "feature.warning_signs": "সতর্ক লক্ষণ চেকার",
    // footer.account
    "footer.account": "অ্যাকাউন্ট",
    // footer.copyright
    "footer.copyright": "© DermaCheckerBD. বিশ্ববিদ্যালয় ক্যাপস্টোন প্রোজেক্ট। সকল প্রেডিকশন পরীক্ষামূলক এবং চিকিৎসা পরামর্শ হিসেবে বিবেচিত হবে না।",
    // footer.privacy_disclaimer
    "footer.privacy_disclaimer": "প্রাইভেসি ও দাবিত্যাগ",
    // footer.product
    "footer.product": "প্রোডাক্ট",
    // footer.project
    "footer.project": "প্রোজেক্ট",
    // footer.register
    "footer.register": "রেজিস্টার",
    // footer.research
    "footer.research": "গবেষণা",
    // footer.tagline
    "footer.tagline": "একটি পরীক্ষামূলক ত্বকের লেসন বিশ্লেষণ প্রোটোটাইপ। এটি কোনো মেডিকেল ডিভাইস নয়। প্রেডিকশনগুলো অযাচাইকৃত এবং ভুল হতে পারে। এই টুল পেশাদার ডার্মাটোলজি মূল্যায়নের বিকল্প নয়।",
    // form.validation_email
    "form.validation_email": "একটি সঠিক ইমেইল ঠিকানা লিখুন।",
    // form.validation_password
    "form.validation_password": "পাসওয়ার্ডটি নির্ধারিত শর্ত পূরণ করে না।",
    // form.validation_required
    "form.validation_required": "এই ঘরটি পূরণ করুন।",
    // history.title
    "history.title": "প্রেডিকশন হিস্ট্রি",
    // nav.about
    "nav.about": "পরিচিতি",
    // nav.admin
    "nav.admin": "অ্যাডমিন",
    // nav.dashboard
    "nav.dashboard": "ড্যাশবোর্ড",
    // nav.doctor_panel
    "nav.doctor_panel": "ডাক্তার প্যানেল",
    // nav.features
    "nav.features": "ফিচার",
    // nav.home
    "nav.home": "হোম",
    // nav.how_it_works
    "nav.how_it_works": "যেভাবে কাজ করে",
    // nav.language
    "nav.language": "ভাষা",
    // nav.main
    "nav.main": "প্রধান নেভিগেশন",
    // nav.profile
    "nav.profile": "প্রোফাইল",
    // nav.sign_in
    "nav.sign_in": "সাইন ইন",
    // nav.sign_out
    "nav.sign_out": "সাইন আউট",
    // nav.skip_to_content
    "nav.skip_to_content": "মূল কনটেন্টে যান",
    // nav.start_scan
    "nav.start_scan": "স্ক্যান শুরু",
    // nav.toggle
    "nav.toggle": "নেভিগেশন খুলুন বা বন্ধ করুন",
    // notice.error
    "notice.error": "কাজটি সম্পন্ন করা যায়নি। আবার চেষ্টা করুন।",
    // notice.success
    "notice.success": "কাজটি সফলভাবে সম্পন্ন হয়েছে।",
    // overlay.disclaimer
    "overlay.disclaimer": "প্রগ্রেস ইন্ডিকেটরগুলি ইলাস্ট্রেটিভ। সার্ভার রেসপন্স দিলেই আসল কমপ্লিশন সনাক্ত হয়।",
    // overlay.stage1
    "overlay.stage1.sub": "পিক্সেল কনভার্ট, রিসাইজ, নরমালাইজ",
    "overlay.stage1.title": "মডেল ইনপুট প্রস্তুত হচ্ছে",
    // overlay.stage2
    "overlay.stage2.sub": "মডেলের মধ্য দিয়ে ফরওয়ার্ড পাস",
    "overlay.stage2.title": "ResNet50 ইনফারেন্স চলছে",
    // overlay.stage3
    "overlay.stage3.sub": "৭টি সমর্থিত শ্রেণির মধ্যে ফলাফল যাচাই",
    "overlay.stage3.title": "ক্লাস প্রবাবিলিটি হিসাব হচ্ছে",
    // overlay.stage4
    "overlay.stage4.sub": "রেকর্ড সংরক্ষণ, রিপোর্ট URL তৈরি",
    "overlay.stage4.title": "ভিজ্যুয়াল রিপোর্ট প্রস্তুত হচ্ছে",
    // overlay.subtitle
    "overlay.subtitle": "এই ট্যাব খোলা রাখুন। এতে সাধারণত কয়েক সেকেন্ড লাগে।",
    // overlay.title
    "overlay.title": "আপনার ত্বকের ছবি বিশ্লেষণ হচ্ছে",
    // ph.body_location_example
    "ph.body_location_example": "যেমন: বাম হাত, কবজির ৫ সেমি উপরে",
    // ph.label_example
    "ph.label_example": "যেমন: বাম হাতের তিল",
    // ph.notes_example
    "ph.notes_example": "যেকোনো তথ্য — আকার, পরিবর্তনের ইতিহাস ইত্যাদি",
    // ph.optional
    "ph.optional": "ঐচ্ছিক",
    // ph.photo_note_example
    "ph.photo_note_example": "যেমন: সকাল, ইনডোর আলো",
    // predict.camera_hint
    "predict.camera_hint": "মোবাইলে এটি ক্যামেরা ক্যাপচার অফার করবে।",
    // predict.classes_sub
    "predict.classes_sub": "পূর্বাভাসে ম্যালিগন্যান্ট ও বেনাইন—উভয় ধরনের শ্রেণি থাকতে পারে।",
    // predict.classes_title
    "predict.classes_title": "সমর্থিত ত্বকের শ্রেণি",
    // predict.drop_hint
    "predict.drop_hint": "অথবা ক্লিক করে ব্রাউজ করুন · JPG, PNG, WEBP · সর্বোচ্চ 10 MB",
    // predict.drop_text
    "predict.drop_text": "ত্বকের লেসনের ছবি ড্র্যাগ ও ড্রপ করুন",
    // predict.eyebrow
    "predict.eyebrow": "ত্বকের ছবি বিশ্লেষণ",
    // predict.image_name
    "predict.image_name": "ছবির নাম",
    // predict.image_name_help
    "predict.image_name_help": "সংরক্ষিত ছবির হিস্ট্রিতে এই নামটি দেখানো হবে।",
    // predict.important
    "predict.important": "গুরুত্বপূর্ণ:উচ্চ Confidence Score মানেই এই নয় যে প্রেডিকশনটি চিকিৎসাবিজ্ঞানের দৃষ্টিতে সঠিক। এই সিস্টেমটি শুধুমাত্র শিক্ষামূলক ও গবেষণার উদ্দেশ্যে তৈরি করা হয়েছে; এটি কোনো চিকিৎসা নির্ণয়ের বিকল্প নয়। সঠিক মূল্যায়নের জন্য একজন যোগ্য চর্মরোগ বিশেষজ্ঞ বা স্বাস্থ্যসেবা পেশাদারের পরামর্শ নিন।",
    // predict.privacy_note
    "predict.privacy_note": "ছবি Django ব্যাকএন্ডে প্রসেস হয়। চ্যাটবট API-তে পাঠানো হয় না।",
    // predict.processing
    "predict.processing": "প্রসেসিং…",
    // predict.submit
    "predict.submit": "ইমেজ কোয়ালিটি চেক ও বিশ্লেষণ",
    // predict.subtitle
    "predict.subtitle": "আরও নির্ভুল প্রেডিকশনের জন্য ডার্মোস্কোপিক ছবি ব্যবহার করুন। এই সিস্টেমটি শুধুমাত্র গবেষণার উদ্দেশ্যে তৈরি করা হয়েছে; এটি কোনো চিকিৎসা নির্ণয়ের বিকল্প নয়। সঠিক রোগনির্ণয় ও চিকিৎসার জন্য সর্বদা একজন যোগ্য চর্মরোগ বিশেষজ্ঞের পরামর্শ নিন।",
    // predict.timeout_alert
    "predict.timeout_alert": "প্রেডিকশন অনেক সময় নিচ্ছে। অনুগ্রহ করে আবার চেষ্টা করুন।",
    // predict.title
    "predict.title": "ত্বকের লেসনের ছবি আপলোড করুন",
    // quality.adequate
    "quality.adequate": "ছবির মাপ যথেষ্ট: {{size}} পিক্সেল।",
    // quality.aspect_detail
    "quality.aspect_detail": "ছবির অনুপাত = {{value}}। {{outcome}}",
    // quality.aspect_ok
    "quality.aspect_ok": "ছবির অনুপাত স্বাভাবিক।",
    // quality.blur_detail
    "quality.blur_detail": "Laplacian variance = {{value}} (সীমা {{threshold}})। {{outcome}}",
    // quality.blurry
    "quality.blurry": "ছবিটি ঝাপসা মনে হচ্ছে।",
    // quality.brightness_detail
    "quality.brightness_detail": "গড় উজ্জ্বলতা = {{value}}। {{outcome}}",
    // quality.brightness_ok
    "quality.brightness_ok": "আলো যথাযথ।",
    // quality.detail_lost
    "quality.detail_lost": "আলোর কারণে কিছু বিবরণ হারিয়েছে।",
    // quality.exposure_detail
    "quality.exposure_detail": "অতিরিক্ত উজ্জ্বল পিক্সেল: {{highlights}}%, অন্ধকার পিক্সেল: {{shadows}}%। {{outcome}}",
    // quality.exposure_ok
    "quality.exposure_ok": "আলোর মাত্রা গ্রহণযোগ্য।",
    // quality.label
    "quality.label.aspect": "ফ্রেমিং",
    "quality.label.blur": "ছবির স্পষ্টতা",
    "quality.label.brightness": "উজ্জ্বলতা",
    "quality.label.exposure": "আলোর এক্সপোজার",
    "quality.label.resolution": "রেজল্যুশন",
    "quality.label.skin_plausibility": "ত্বকের ছবি কি না",
    // quality.not_typical_skin
    "quality.not_typical_skin": "এটি সাধারণ ত্বকের ছবির মতো দেখাচ্ছে না।",
    // quality.plausible
    "quality.plausible": "ত্বকের ছবির মতো মনে হচ্ছে।",
    // quality.sharp_enough
    "quality.sharp_enough": "ছবি যথেষ্ট স্পষ্ট।",
    // quality.skin_detail
    "quality.skin_detail": "ত্বকের রঙের পিক্সেল ≈ {{value}}%। {{outcome}}",
    // quality.suggest_blur
    "quality.suggest_blur": "ক্যামেরা স্থির রাখুন, দাগের ওপর ফোকাস করুন এবং ভালো আলো নিশ্চিত করুন।",
    // quality.suggest_brightness_high
    "quality.suggest_brightness_high": "আলো কমান অথবা সরাসরি আলো থেকে সরে আসুন।",
    // quality.suggest_brightness_low
    "quality.suggest_brightness_low": "ঘরের আলো বাড়ান; সরাসরি ঝলক এড়িয়ে চলুন।",
    // quality.suggest_exposure
    "quality.suggest_exposure": "আলো এমনভাবে ঠিক করুন যাতে উজ্জ্বল ও অন্ধকার অংশের বিবরণ দেখা যায়।",
    // quality.suggest_framing
    "quality.suggest_framing": "দাগটি মাঝখানে ও স্পষ্ট রেখে আবার ছবি তুলুন।",
    // quality.suggest_resolution
    "quality.suggest_resolution": "ক্যামেরাটি কাছে আনুন অথবা বেশি রেজল্যুশনের ক্যামেরা ব্যবহার করুন।",
    // quality.suggest_skin
    "quality.suggest_skin": "শরীরের ত্বকের কাছ থেকে ছবি তুলুন। ডায়াগ্রাম, স্ক্রিনশট বা অন্য ছবি দেবেন না।",
    // quality.too_bright
    "quality.too_bright": "ছবি খুব উজ্জ্বল।",
    // quality.too_dark
    "quality.too_dark": "ছবি খুব অন্ধকার।",
    // quality.too_large
    "quality.too_large": "ছবি বড়: {{size}} পিক্সেল। ভেতরে ছোট করে নেওয়া হবে।",
    // quality.too_small
    "quality.too_small": "ছবি খুব ছোট: {{size}} পিক্সেল (ছোট পাশ অন্তত {{min}} পিক্সেল হওয়া দরকার)।",
    // quality.unusual_cropping
    "quality.unusual_cropping": "ছবির ফ্রেমিং অস্বাভাবিক।",
    // result.professional_review_body
    "result.professional_review_body": "পরীক্ষামূলক মডেলটি একটি উদ্বেগজনক শ্রেণি দেখিয়েছে। এটি রোগ নির্ণয় নয়; যোগ্য চর্মরোগ বিশেষজ্ঞের মূল্যায়ন নিন।",
    // result.professional_review_title
    "result.professional_review_title": "বিশেষজ্ঞের মূল্যায়ন নিন",
    // pw.server.code_sent (Forgot Password — flash message)
    "pw.server.code_sent": "ইমেইলটি যদি নিবন্ধিত থাকে, তাহলে একটি ৬-ডিজিটের কোড পাঠানো হয়েছে। এটি ৫ মিনিট পরে মেয়াদোত্তীর্ণ হবে।",
    // pw.server.code_resent
    "pw.server.code_resent": "নতুন একটি ৬-ডিজিটের কোড পাঠানো হয়েছে। এটি ৫ মিনিট পরে মেয়াদোত্তীর্ণ হবে।",
    // pw.server.hourly_limit
    "pw.server.hourly_limit": "আপনি অনেকবার কোড চেয়েছেন। এক ঘণ্টা পরে আবার চেষ্টা করুন।",
    // pw.server.invalid_code
    "pw.server.invalid_code": "কোডটি সঠিক নয় অথবা মেয়াদোত্তীর্ণ হয়েছে। আবার চেষ্টা করুন।",
    // pw.server.locked
    "pw.server.locked": "অনেকবার ভুল হয়েছে। অনুগ্রহ করে নতুন কোড নিয়ে আবার চেষ্টা করুন।",
    // pw.server.password_changed
    "pw.server.password_changed": "আপনার পাসওয়ার্ড পরিবর্তন হয়েছে। অনুগ্রহ করে নতুন পাসওয়ার্ড দিয়ে সাইন ইন করুন।",
    // pw.server.send_failed
    "pw.server.send_failed": "এখন ইমেইল পাঠানো যায়নি। কিছুক্ষণ পরে আবার চেষ্টা করুন।",
    // pw.server.session_expired
    "pw.server.session_expired": "আপনার পাসওয়ার্ড রিসেট সেশনের মেয়াদ শেষ হয়েছে। অনুগ্রহ করে আবার শুরু করুন।",
    // pw.server.too_many_requests
    "pw.server.too_many_requests": "অনেকবার অনুরোধ করা হয়েছে। এক মিনিট অপেক্ষা করে আবার চেষ্টা করুন।",
    // pw.server.verified
    "pw.server.verified": "কোড যাচাই হয়েছে। অনুগ্রহ করে একটি নতুন পাসওয়ার্ড দিন।",
    // pw.server.wait (dynamic: "Please wait N more second(s) before requesting a new code.")
    "pw.server.wait": "নতুন কোড চাওয়ার আগে {{n}} সেকেন্ড অপেক্ষা করুন।",
    // server.avoid_screenshot
    "server.avoid_screenshot": "স্ক্রিনশট, ডায়াগ্রাম বা ত্বক নয়—এমন বস্তুর ছবি এড়িয়ে চলুন।",
    // server.clear_closeup
    "server.clear_closeup": "ত্বকের দাগের পরিষ্কার, ভালো আলোতে তোলা কাছের ছবি আপলোড করুন।",
    // server.correct_errors
    "server.correct_errors": "নিচের ত্রুটিগুলো ঠিক করুন।",
    // server.corrupt_image
    "server.corrupt_image": "ফাইলটি নষ্ট অথবা বৈধ ছবি নয়।",
    // server.dimension_details
    "server.dimension_details": "সর্বনিম্ন সমর্থিত বাহু: {{min}} পিক্সেল। সর্বোচ্চ: {{max}} পিক্সেল।",
    // server.dimensions
    "server.dimensions": "ছবির মাপ {{width}}×{{height}} পিক্সেল, যা সমর্থিত সীমার বাইরে।",
    // server.file_too_large
    "server.file_too_large": "ফাইলটি অনেক বড় ({{size}} KB)। সর্বোচ্চ ১০ MB হতে পারে।",
    // server.image_too_large
    "server.image_too_large": "ছবিটি অনেক বড়। সর্বোচ্চ ১০ MB হতে পারে।",
    // server.need_two_images
    "server.need_two_images": "তুলনা করতে অন্তত ২টি ছবি আপলোড করুন।",
    // server.no_files
    "server.no_files": "কোনো ফাইল আপলোড করা হয়নি।",
    // server.no_image
    "server.no_image": "কোনো ছবি দেওয়া হয়নি।",
    // server.non_skin
    "server.non_skin": "এই ছবিটি ত্বকের ছবি হিসেবে শনাক্ত করা যায়নি। চালিয়ে যেতে অনুগ্রহ করে ত্বকের কোনো ক্ষত বা দাগের একটি পরিষ্কার ছবি আপলোড করুন।",
    // server.not_skin
    "server.not_skin": "এই ছবিটি সাধারণ ত্বকের দাগের মতো দেখাচ্ছে না। মডেলের ফলাফল নির্ভরযোগ্য নাও হতে পারে।",
    // server.photo_added
    "server.photo_added": "ছবি যোগ করা হয়েছে।",
    // server.photo_removed
    "server.photo_removed": "ছবি সরানো হয়েছে।",
    // server.prediction_failed
    "server.prediction_failed": "বিশ্লেষণ সম্পন্ন করা যায়নি। পরে আবার চেষ্টা করুন।",
    // server.recapture
    "server.recapture": "উপযুক্ত ফ্রেমে আবার ছবি তুলুন।",
    // server.record_created
    "server.record_created": "লেসন রেকর্ড {{id}} তৈরি হয়েছে।",
    // server.record_deleted
    "server.record_deleted": "লেসন রেকর্ড মুছে ফেলা হয়েছে।",
    // server.skin_ratio
    "server.skin_ratio": "ত্বকের রঙের পিক্সেলের অনুপাত: {{ratio}}%। স্বয়ংক্রিয় সীমার-বাইরের ছবি শনাক্তকরণ চালু নেই।",
    // server.too_many_files
    "server.too_many_files": "একবারে সর্বোচ্চ {{max}}টি ছবি দেওয়া যাবে।",
    // server.unsupported_image
    "server.unsupported_image": "এই ছবির ফাইলের ধরন সমর্থিত নয়।",
    // server.unsupported_type
    "server.unsupported_type": "এই ফাইলের ধরন সমর্থিত নয়: {{type}}। JPG, PNG বা WEBP ব্যবহার করুন।",
    // upload.disclaimer_body
    "upload.disclaimer_body": "উচ্চ কনফিডেন্স স্কোর মানে এই নয় যে প্রেডিকশনটি চিকিৎসাগতভাবে সঠিক। এই সিস্টেমটি শিক্ষামূলক/গবেষণার উদ্দেশ্যে তৈরি এবং এটি কোনো চিকিৎসা রোগনির্ণয়ের টুল নয়। সঠিক মূল্যায়নের জন্য একজন যোগ্য চর্ম বিশেষজ্ঞ বা স্বাস্থ্যসেবা পেশাদারের সাথে পরামর্শ করুন।",
    // upload.error
    "upload.error.file_size": "ফাইলটি খুব বড় ({{size}} MB)। সর্বোচ্চ ১০ MB হতে পারে।",
    "upload.error.file_type": "এই ফাইলের ধরন সমর্থিত নয়: {{type}}। JPG, PNG বা WEBP ব্যবহার করুন।",
    "upload.error.prepare": "এই ব্রাউজারে নির্বাচিত ছবিটি প্রস্তুত করা যায়নি। অনুগ্রহ করে আবার নির্বাচন করুন।",
    // upload.form_error
    "upload.form_error": "নিচের ত্রুটিগুলো ঠিক করুন।",
    // upload.important
    "upload.important": "গুরুত্বপূর্ণ:",
    // upload.rejected
    "upload.rejected": "আপলোড গ্রহণ করা যায়নি",
    // upload.remove
    "upload.remove": "সরান",
    // upload.replace
    "upload.replace": "পরিবর্তন",
    // upload.status_ready
    "upload.status_ready": "আপলোডের জন্য প্রস্তুত",
  });

  // English overrides for server-rendered Bengali content
  Object.assign(window.DERMA_TRANSLATIONS.en, {
    // category.benign
    "category.benign": "Benign",
    // category.malignant
    "category.malignant": "Malignant",
    // category.pre_malignant
    "category.pre_malignant": "Pre-malignant",
    // category.unknown
    "category.unknown": "Unknown",
    // class-name.akiec
    "class-name.akiec": "Actinic Keratosis / Bowen's Disease",
    // class-name.bcc
    "class-name.bcc": "Basal Cell Carcinoma",
    // class-name.bkl
    "class-name.bkl": "Benign Keratosis-like Lesion",
    // class-name.df
    "class-name.df": "Dermatofibroma",
    // class-name.mel
    "class-name.mel": "Melanoma",
    // class-name.nv
    "class-name.nv": "Melanocytic Nevus (Common Mole)",
    // class-name.vasc
    "class-name.vasc": "Vascular Lesion",
    // upload.disclaimer_body
    "upload.disclaimer_body": "a high confidence score does not mean the prediction is medically correct. This system is developed for educational/research purposes and is not a medical diagnostic tool. Consult a qualified dermatologist or healthcare professional for proper evaluation.",
    // upload.important
    "upload.important": "Important:",
  });
})();
