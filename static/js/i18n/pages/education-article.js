/* DermaCheckerBD — বাংলা অনুবাদ: Library Article
 * ফাইল: static/js/i18n/pages/education-article.js
 * প্রিফিক্স: article
 *
 * এই পেজটি নিজের অনুবাদ ফাইল base.html-এর {% block page_i18n %} ব্লকে লোড করে।
 * শেয়ার্ড কীগুলো (navbar, footer, chatbot, quality/server ইত্যাদি) common.js-এ।
 */
(function () {
  'use strict';

  window.DERMA_TRANSLATIONS = window.DERMA_TRANSLATIONS || { bn: {}, en: {} };
  window.DERMA_TRANSLATIONS.bn = window.DERMA_TRANSLATIONS.bn || {};
  window.DERMA_TRANSLATIONS.en = window.DERMA_TRANSLATIONS.en || {};


  // English overrides for server-rendered Bengali content
  Object.assign(window.DERMA_TRANSLATIONS.en, {
    // article.abcde-rule
    "article.abcde-rule.body.0.heading": "What is the ABCDE rule?",
    "article.abcde-rule.body.0.text": "The ABCDE rule is a screening tool that helps you decide whether a mole warrants a dermatologist's attention. It is not a diagnostic tool — only a professional examination (and biopsy if needed) can confirm or rule out melanoma. Use it as part of a monthly full-body self-examination.",
    "article.abcde-rule.body.1.heading": "A — Asymmetry",
    "article.abcde-rule.body.1.text": "One half of the lesion does not match the other. Benign moles are usually symmetric; melanomas often have an irregular shape where one side looks different from the other.",
    "article.abcde-rule.body.2.heading": "B — Border irregularity",
    "article.abcde-rule.body.2.text": "The edges are uneven, notched, scalloped, or blurred rather than smooth and even. An indistinct border is a well-known warning sign.",
    "article.abcde-rule.body.3.heading": "C — Colour variation",
    "article.abcde-rule.body.3.text": "The colour is not uniform. Multiple shades of brown, black, blue, red, or white within the same lesion are suspicious. Benign moles usually have one or two shades of brown.",
    "article.abcde-rule.body.4.heading": "D — Diameter",
    "article.abcde-rule.body.4.text": "The lesion is larger than 6 mm (about the diameter of a pencil eraser). Melanomas are usually larger, although they can be smaller when first detected.",
    "article.abcde-rule.body.5.heading": "E — Evolving",
    "article.abcde-rule.body.5.text": "The lesion is changing in size, shape, colour, or elevation, or has started to itch, bleed, or crust. Change is one of the strongest warning signs — even if other ABCD criteria are not met.",
    "article.abcde-rule.body.6.heading": "Limitations",
    "article.abcde-rule.body.6.text": "Some melanomas do not fit the ABCDE rule — nodular melanoma, for example, can be small, symmetric, and uniform in colour. The \"ugly duckling sign\" (a mole that looks different from all the others) is an additional screening tool. If you are concerned about any lesion, professional examination is needed regardless of the ABCDE score.",
    "article.abcde-rule.summary": "A simple five-point checklist that dermatologists teach patients to self-screen for the warning signs of melanoma.",
    "article.abcde-rule.title": "The ABCDE Rule for Spotting Melanoma",
    // article.self-exam
    "article.self-exam.body.0.heading": "Why monthly?",
    "article.self-exam.body.0.text": "Most skin cancers, including melanoma, are first detected by the patient or their partner — not by a clinician. Monthly self-examination helps you build a mental baseline so that any change becomes noticeable. Combined with annual professional skin exams for high-risk individuals, it catches most concerning lesions early.",
    "article.self-exam.body.1.heading": "What you need",
    "article.self-exam.body.1.text": "A full-length mirror, a hand-held mirror, a well-lit room, a hair-dryer (for the scalp), and a body map or smartphone camera to track changes over time.",
    "article.self-exam.body.2.heading": "The routine",
    "article.self-exam.body.2.text": "1) Face: examine ears, lips, and around the eyes. 2) Scalp: use a hair-dryer on low to part the hair section by section, or have a partner help. 3) Hands: palms, backs, between fingers, under nails. 4) Arms: full extension, including underarms. 5) Torso: front, back, and sides. Use a hand-held mirror for hard-to-see areas. 6) Lower body: front and back of legs, soles (including soles and between toes), genitals, and buttocks.",
    "article.self-exam.body.3.heading": "What to look for",
    "article.self-exam.body.3.text": "New moles (especially after age 40), changing moles (size, shape, colour, elevation), the \"ugly duckling\" that looks different from your other moles, sores that do not heal within 3 weeks, and any lesion that itches, bleeds, or hurts. Use the ABCDE rule as a checklist.",
    "article.self-exam.body.4.heading": "When to seek care",
    "article.self-exam.body.4.text": "Any change you can see, feel, or photograph over 2–3 months warrants examination. Photograph any concerning lesion next to a ruler with the date — this helps the dermatologist judge whether it is truly evolving.",
    "article.self-exam.summary": "A 10-minute monthly routine that catches new and changing lesions early — when treatment is most effective.",
    "article.self-exam.title": "How to Perform a Monthly Skin Self-Examination",
    // article.sun-protection
    "article.sun-protection.body.0.heading": "Why it matters",
    "article.sun-protection.body.0.text": "Ultraviolet (UV) rays from the sun (and tanning beds) damage the DNA in skin cells. Cumulative damage drives most skin cancers, including basal cell carcinoma, squamous cell carcinoma, and melanoma. The UV index forecast is widely available — when the index is 3 or higher, sun protection is recommended for all skin types.",
    "article.sun-protection.body.1.heading": "Sunscreen",
    "article.sun-protection.body.1.text": "Use a broad-spectrum, water-resistant sunscreen with SPF 30 or higher. Apply 15 minutes before sun exposure and reapply every 2 hours, after swimming, or after heavy sweating. Use about 30 ml (one shot glass) for full-body coverage. Check the expiry date — most sunscreens lose effectiveness after 3 years.",
    "article.sun-protection.body.2.heading": "Protective clothing",
    "article.sun-protection.body.2.text": "Long-sleeved shirts, long pants, and tightly woven fabric block more UV than thin, light-coloured fabric. Some clothing carries a UPF (Ultraviolet Protection Factor) rating — UPF 50+ blocks 98% of UV. A wide-brimmed hat protects the face, ears, and neck.",
    "article.sun-protection.body.3.heading": "Shade and timing",
    "article.sun-protection.body.3.text": "UV intensity is highest between 10am and 4pm. Seek shade during these hours when possible. Remember that water, sand, and snow reflect UV — shade alone does not eliminate exposure.",
    "article.sun-protection.body.4.heading": "Sunglasses",
    "article.sun-protection.body.4.text": "Wear sunglasses that block 99–100% of UVA and UVB. UV exposure contributes to cataracts and ocular melanoma.",
    "article.sun-protection.body.5.heading": "Tanning beds",
    "article.sun-protection.body.5.text": "Avoid tanning beds entirely. The International Agency for Research on Cancer classifies UV tanning devices as Group 1 carcinogens (the same category as tobacco and asbestos).",
    "article.sun-protection.summary": "UV exposure is the main modifiable risk factor for skin cancer. Practical, evidence-based sun-protection habits.",
    "article.sun-protection.title": "Sun Protection: The Most Important Habit for Preventing Skin Cancer",
    // article.when-to-see-doctor
    "article.when-to-see-doctor.body.0.heading": "Urgent (within days)",
    "article.when-to-see-doctor.body.0.text": "A lesion that is bleeding on its own, growing rapidly, painful, or a sore that has not healed for 3+ weeks. A pigmented lesion that meets any one ABCDE criterion, especially \"Evolving\". A new dark spot under a nail (especially the thumb or big toe) that is not from injury.",
    "article.when-to-see-doctor.body.1.heading": "Soon (within weeks)",
    "article.when-to-see-doctor.body.1.text": "A new mole appearing after age 40. A mole that looks different from the others (ugly duckling). Persistent itching, tenderness, or crusting on a lesion. A pearly or waxy raised bump that cycles between bleeding and healing. A pink, scaly patch on sun-exposed skin that does not go away.",
    "article.when-to-see-doctor.body.2.heading": "Routine (within months)",
    "article.when-to-see-doctor.body.2.text": "An annual full-body skin examination if you have: more than 50 moles; fair skin and a history of repeated sunburns; a personal or family history of skin cancer; immunosuppression; or extensively sun-damaged skin. Anyone with these risk factors should have a baseline examination with a dermatologist.",
    "article.when-to-see-doctor.body.3.heading": "What to bring to the appointment",
    "article.when-to-see-doctor.body.3.text": "A list of lesions that concern you, with approximate dates when first noticed. Dated photos if available. Your complete medical history, including any prior skin biopsy or removal. A list of medications you take — some cause photosensitivity. Family history of skin cancer.",
    "article.when-to-see-doctor.body.4.heading": "What to expect",
    "article.when-to-see-doctor.body.4.text": "The dermatologist examines lesions using bright light and a dermatoscope (a 10x magnifier with polarised light). If anything looks suspicious, a small biopsy (usually shave or punch) is performed under local anaesthesia and sent to a pathologist. Results typically take 1–2 weeks.",
    "article.when-to-see-doctor.summary": "Clear, situation-specific guidance on when a lesion needs professional examination — and how soon.",
    "article.when-to-see-doctor.title": "When to See a Dermatologist",
  });
})();
