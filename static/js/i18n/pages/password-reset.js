/* DermaCheckerBD — বাংলা অনুবাদ: Forgot Password (6-digit e-mail OTP)
 * ফাইল: static/js/i18n/pages/password-reset.js
 * প্রিফিক্স: pw
 *
 * এই ফাইল forgot_password / verify_otp / reset_password — তিন পেজেই
 * base.html-এর {% block page_i18n %} ব্লকে লোড করা হয় (একই ফ্লো-এর পেজ)।
 * ফ্ল্যাশ মেসেজ (pw.server.*) শেয়ার্ড common.js-এ — কারণ সেগুলো
 * রিডাইরেক্টের পরে অন্য পেজেও দেখা যেতে পারে (যেমন লগইন পেজ)।
 */
(function () {
  'use strict';

  window.DERMA_TRANSLATIONS = window.DERMA_TRANSLATIONS || { bn: {}, en: {} };
  window.DERMA_TRANSLATIONS.bn = window.DERMA_TRANSLATIONS.bn || {};
  window.DERMA_TRANSLATIONS.en = window.DERMA_TRANSLATIONS.en || {};

  Object.assign(window.DERMA_TRANSLATIONS.bn, {
    // pw.back_to_sign_in
    "pw.back_to_sign_in": "সাইন ইনে ফিরে যান",
    // pw.forgot_badge
    "pw.forgot_badge": "পাসওয়ার্ড সহায়তা",
    // pw.forgot_email_label
    "pw.forgot_email_label": "ইমেইল ঠিকানা",
    // pw.forgot_send
    "pw.forgot_send": "কোড পাঠান",
    // pw.forgot_sub
    "pw.forgot_sub": "আপনার অ্যাকাউন্টের ইমেইল ঠিকানা দিন — পাসওয়ার্ড রিসেট করার জন্য আমরা একটি ৬-ডিজিটের কোড ইমেইল করব।",
    // pw.forgot_title
    "pw.forgot_title": "পাসওয়ার্ড ভুলে গেছেন?",
    // pw.resend
    "pw.resend": "কোড আবার পাঠান",
    // pw.resend_wait (Resend-button countdown)
    "pw.resend_wait": "আবার পাঠানো যাবে {{s}} সেকেন্ডে",
    // pw.reset_badge
    "pw.reset_badge": "প্রায় শেষ",
    // pw.reset_save
    "pw.reset_save": "নতুন পাসওয়ার্ড সংরক্ষণ করুন",
    // pw.reset_sub
    "pw.reset_sub": "এমন একটি শক্তিশালী পাসওয়ার্ড দিন যা অন্য কোথাও ব্যবহার করেন না। এখন থেকে এটি দিয়েই সাইন ইন করবেন।",
    // pw.reset_title
    "pw.reset_title": "নতুন পাসওয়ার্ড দিন",
    // pw.verify_badge
    "pw.verify_badge": "নিরাপত্তা যাচাই",
    // pw.verify_code_label
    "pw.verify_code_label": "৬-ডিজিটের কোড",
    // pw.verify_confirm
    "pw.verify_confirm": "কোড যাচাই করুন",
    // pw.verify_expiry
    "pw.verify_expiry": "কোডটি ৫ মিনিট পরে মেয়াদোত্তীর্ণ হবে এবং শুধুমাত্র একবার ব্যবহার করা যাবে।",
    // pw.verify_help
    "pw.verify_help": "কোড পাননি? নিচের Resend বোতাম ব্যবহার করুন।",
    // pw.verify_sub
    "pw.verify_sub": "আমরা কোডটি ইমেইল করে পাঠিয়েছি",
    // pw.verify_title
    "pw.verify_title": "৬-ডিজিটের কোড দিন",
  });
})();
