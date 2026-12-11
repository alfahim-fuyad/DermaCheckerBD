/* DermaCheckerBD — বাংলা অনুবাদ: Sign In / Sign Up
 * ফাইল: static/js/i18n/pages/auth.js
 * প্রিফিক্স: auth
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
    // auth.create_account
    "auth.create_account": "অ্যাকাউন্ট তৈরি করুন",
    // auth.forgot_password
    "auth.forgot_password": "পাসওয়ার্ড ভুলে গেছেন?",
    // auth.google_sign_in
    "auth.google_sign_in": "Google দিয়ে চালিয়ে যান",
    // auth.have_account
    "auth.have_account": "ইতিমধ্যে অ্যাকাউন্ট আছে?",
    // auth.identifier_label
    "auth.identifier_label": "ইউজারনেম বা ইমেইল",
    // auth.identifier_ph
    "auth.identifier_ph": "আপনার ইউজারনেম বা ইমেইল",
    // auth.new_account
    "auth.new_account": "নতুন অ্যাকাউন্ট",
    // auth.no_account
    "auth.no_account": "অ্যাকাউন্ট নেই?",
    // auth.or_email
    "auth.or_email": "অথবা ইমেইল দিয়ে চালিয়ে যান",
    // auth.password_label
    "auth.password_label": "পাসওয়ার্ড",
    // auth.password_ph
    "auth.password_ph": "আপনার পাসওয়ার্ড",
    // auth.sign_in
    "auth.sign_in": "সাইন ইন",
    // auth.sign_in_sub
    "auth.sign_in_sub": "আপনার সংরক্ষিত প্রেডিকশন হিস্ট্রি এবং লেসন ট্র্যাকার অ্যাক্সেস করুন।",
    // auth.signup_sub
    "auth.signup_sub": "প্রেডিকশন হিস্ট্রি সংরক্ষণ এবং লেসন ফলো-আপ ট্র্যাকার ব্যবহার করতে সাইন আপ করুন।",
    // auth.welcome_back
    "auth.welcome_back": "আবার স্বাগতম",
  });
})();
