# Khamsat "add service" form: fields, limits, tips

Limits marked ✅ were hit as real form errors. Others are unknown; when unsure, keep text short and tell the seller to check the counter in the form.

| Order | Field (Arabic) | Limit | Tips |
|---|---|---|---|
| 1 | التصنيف / التصنيف الفرعي | pick one | Most specific subcategory that matches the deliverable. |
| 2 | عنوان الخدمة | unknown; keep ≤ 70 characters | What the buyer gets, not adjectives. Include the search words buyers use (e.g. "تصميم شعار", "AI Agent", "ترجمة"). No price, no "الأفضل". Its promise must fit the base scope. |
| 3 | السعر الأساسي | price field only | Entry price; see `first-clients.md`. |
| 4 | مدة التسليم | days | For the base order only. |
| 5 | وصف الخدمة | ✅ 900 characters per paragraph | Safest: keep the whole description ≤ 900. Structure: hook → who you are → «حجم العمل في الخدمة الأساسية» with numbers → add-ons in one line → samples → third-party costs → ask the buyer to message first. No price numbers. |
| 6 | مميزات الخدمة (list) | ✅ item title ≤ 60; ✅ content required | 3–6 items. Why choose you: true for the base order. Don't list add-ons as features. |
| 7 | ما الذي سيحصل عليه المشتري (list) | ✅ item title ≤ 60; ✅ content required | One item per counted deliverable of the base scope. Must match the description's scope section. |
| 8 | التطويرات (add-ons) | title + price + extra days | Each add-on = one concrete extra (more units, faster delivery, extra format, extra feature, support period). Cheapest/most obvious first. Every add-on mentioned anywhere else must exist here. |
| 9 | تعليمات للمشتري | unknown; ~300–400 characters worked | Numbered list of what you need to start. Include «لا ترسل كلمات مرور» when access is involved. |
| 10 | الكلمات المفتاحية | ~5 | Words buyers search, mixing Arabic and the English tool name. |
| 11 | الصور / الفيديو | count unknown | Cover first. See `cover-and-gallery.md`. |

## Character counting

Count every letter, space, newline and punctuation mark. Emoji may count as 1 or 2 depending on the counter, so leave a margin. The checker script counts Unicode code points.

## Paste behavior

When a whole multi-paragraph text was pasted at once, the editor once reported a paragraph over 900 characters although no single paragraph was. Either keep the full description ≤ 900 or paste paragraph by paragraph.
