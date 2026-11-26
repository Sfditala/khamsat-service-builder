---
name: khamsat-service-builder
description: Write, review and fix services for Khamsat (خمسات, khamsat.com), the Arab freelance marketplace, so they pass the platform's manual review on the first try and attract first buyers. Use this skill whenever someone wants to add, write, improve or price a service (خدمة) on Khamsat, asks why their Khamsat service was rejected (رفض الخدمة / لم تتم الموافقة على نشر خدمتك), pastes a Khamsat rejection message, wants a pre-submission check, needs a service title, description (وصف الخدمة), features (مميزات الخدمة), deliverables (ما الذي سيحصل عليه المشتري), add-ons (تطويرات), buyer instructions (تعليمات للمشتري), keywords, cover image or gallery guidance, or asks how to get first clients on Khamsat. Use it for any category (design, writing, programming, AI, marketing, translation...), even if the user only says "خمسات" or "خدمة" without asking for a skill.
---

# Khamsat Service Builder

Help a seller publish a Khamsat service that gets approved on the first review and is clear enough that buyers order it.

This skill was built from a real cycle: one AI-agents service was rejected twice by Khamsat's reviewers and then approved. The three rejection reasons, the form error messages, and the final approved texts are documented in `references/`. Everything else is market observation or general advice, and the skill says so.

## Honesty levels (keep these visible to the user)

Khamsat doesn't publish a complete rulebook, and this skill's evidence comes from one service. Label advice so the seller knows how much to trust it:

- **✅ مجرَّب**: came from a real Khamsat rejection message or form error.
- **📋 مرصود**: seen on the market (competitor pages, buyer requests) in November 2026. It may have changed.
- **💡 توصية**: general good practice, not confirmed by Khamsat.

Never present a 📋 or 💡 point as an official Khamsat rule. If the seller hits a rejection reason that isn't in `references/review-rules.md`, treat it as new information: fix it with them and suggest they add it to the skill.

## Language

Write everything the seller will paste into Khamsat in Arabic (Modern Standard Arabic unless they ask for a dialect). Talk to the seller in their own language and dialect. Keep tool and product names (n8n, Figma, WordPress) in Latin script.

## Pick the mode from what the seller asks

The seller rarely needs everything at once. Work out what they want and do that, then offer the next useful step in one line.

| The seller says something like | Mode |
|---|---|
| "بدي أعمل خدمة…" / "اكتبلي خدمة" / "how do I sell X on Khamsat" | **1. Build** |
| pastes their service text, "راجعلي خدمتي", "هل رح تنقبل؟" | **2. Review** |
| pastes a rejection message, "انرفضت خدمتي" | **3. Fix after rejection** |
| asks about the cover, images, gallery | **4. Cover & gallery** |
| "كيف أجيب أول عميل؟", pricing questions, after approval | **5. First clients** |

### 1. Build a service

**Ask before writing.** Good services come from facts the seller has. Skip anything the seller already said, and ask only what's missing.

**How to ask:** whenever you need an answer from the seller, in any mode, use the `AskUserQuestion` tool if it's available. Sellers answer faster by tapping options than by writing paragraphs, and the options themselves teach them what a good answer looks like (e.g. "3 مقترحات" vs "مقترح واحد"). Write the questions and options in the seller's language. The tool takes 1–4 questions per call, each with 2–4 options, and it always adds an "Other" choice for a free answer, so don't add one yourself. Put your recommended option first and add «(مُقترح)» to its label. If you need more than 4 answers, ask the most important 4 first, then a second call. Only if the tool isn't available, ask in one short numbered message instead.

The intake, as a guide (adapt the options to the seller's category):

| Question | Example options |
|---|---|
| What do you deliver in the base order, and in what form? | category-specific, e.g. «شعار واحد بصيغ PNG/JPG» · «شعار + ملفات مصدر» |
| How many units/revisions does the base include? | «3 مقترحات + تعديلان (مُقترح)» · «مقترح واحد + 3 تعديلات» · «مقترحان + تعديل واحد» |
| How long does a base order take you? | «يومان» · «3 أيام (مُقترح)» · «5 أيام» |
| What is your proof of work? | «أعمال لعملاء حقيقيين بإذنهم» · «نماذج تجريبية من صنعي» · «لا يوجد بعد» |
| What extras do clients usually ask for? (multiSelect) | category-specific add-ons, e.g. «ملفات المصدر» · «كرت شخصي» · «دليل هوية» · «تسليم سريع» |
| What can't you do yet? (multiSelect) | category-specific, so it stays out of the service |

**Don't invent the numbers that define the scope.** Counts like the number of concepts, revisions, words or pages come from the seller, because they will have to deliver them. Ask for missing numbers with `AskUserQuestion` (offer 2–4 realistic values). If the seller hasn't given a number and explicitly wants the result now without questions, propose one, and list every proposed number after the fields in one short «راجع هذه الأرقام» section that says where each number appears (e.g. «3 مقترحات: في الوصف، والمميزة 2، وما سيستلمه 1»), so the seller can change it everywhere at once. Don't put markers like «⟵ اقتراح» inside the copy-ready text: a seller who forgets to delete them submits odd text.

Then read `references/form-fields.md` (field order and limits) and `references/review-rules.md`, and write every field. Before you write, settle the **base scope**, because the most common rejection is a vague base (✅ مجرَّب):

- The base price buys a **counted amount of work**: numbers of pages, words, designs, revisions, nodes, minutes, files, concepts, or days. "مهمة رئيسية واحدة" or "تصميم احترافي" is not a scope; "شعار واحد، 3 مقترحات، تعديلان، تسليم بصيغ PNG وSVG خلال 3 أيام" is.
- Everything beyond that base is an **add-on** (تطوير) with its own price and extra days.
- Every claim in the title, description, features, deliverables and images must be true **for the base order**, or be clearly marked as an add-on that actually exists in the add-on list. If the description says "متوفر كتطوير", that add-on must be in the list.
- Only offer what the seller has built or delivered before. If they want to offer something new, tell them to build a sample first.

Use the output template below. Then run the checker (see "Check before handing over").

### 2. Review a service

Read the seller's text against `references/review-rules.md`. Run `scripts/check_service.py` on it. Report as a list of problems, most likely rejection causes first. For each one give: where it is, what's wrong, why a reviewer or buyer would care, and the exact replacement text. Finish with a short verdict: ready to submit, or the 1–3 fixes that matter most.

Look especially for **contradictions** between fields: the title promises more than the base scope, a feature describes an add-on as included, the description mentions an add-on that isn't in the add-on list, the gallery shows work the description doesn't mention, or a "demo" is presented as client work.

### 3. Fix after rejection

Match each line of the rejection message to `references/review-rules.md`. Explain in one or two sentences what the reviewer meant, then give the corrected text for **every field the reason touches**, not just the obvious one. Example: "السعر في الخانة المخصصة فقط" means removing every price from the description, features, deliverables, add-on titles **and images**. Also re-check the fields the message didn't mention, because a resubmission is reviewed again in full. Change those other fields only where they break a rule in `references/review-rules.md` or contradict the fix; put any other improvements (a better title, new add-ons) in a separate, clearly optional section. Every extra change is one more thing the reviewer can object to.

Remind the seller to confirm their edits were **saved** before resubmitting. In the real case behind this skill, one rejection showed the old title because earlier edits hadn't been saved.

### 4. Cover & gallery

Read `references/cover-and-gallery.md`. The cover is a product image, not an ad (✅ مجرَّب): no service title, no price, no description sentences. Help the seller plan what the cover and each gallery image show and in what order. If you can produce images in this environment, design them; otherwise describe them precisely enough for the seller or a designer to make them.

### 5. First clients

Read `references/first-clients.md`. Give a realistic plan: entry pricing, when to raise prices, answering buyer requests in the community, response speed, delivery, and asking for reviews inside Khamsat only. Be honest about timelines; the market data there suggests first reviews take weeks to months, not days.

## Output template for a full service

Present each field in its own copy-ready block, in the order the Khamsat form asks for them, with its character count:

```
## التصنيف
<القسم الرئيسي> ← <القسم الفرعي>

## عنوان الخدمة  (N حرف)
<title>
بديل أقصر: <shorter title>

## السعر الأساسي ومدة التسليم
<price> · <days>   ← يُكتب في خانته فقط، لا في أي نص

## وصف الخدمة  (N حرف، كل فقرة أقل من 900)
<description: hook → who you are → حجم العمل في الخدمة الأساسية بالأرقام → add-ons in one line → samples (labeled demo if demo) → third-party costs → call to ask before ordering>

## مميزات الخدمة  (كل عنصر: عنوان ≤ 60 حرف + محتوى)
| العنوان | المحتوى |

## ما الذي سيحصل عليه المشتري  (كل عنصر: عنوان ≤ 60 حرف + محتوى)
| العنوان | المحتوى |

## التطويرات
| العنوان | السعر | المدة الإضافية |

## تعليمات للمشتري
<numbered list of what you need to start>

## الكلمات المفتاحية
<5 keywords>

## الصور
<cover plan + gallery order>
```

Each copy-ready block holds only the text to paste: put character counts, labels and notes in the heading above the block, never inside it (a title like «تسليم سريع (24)» gets pasted with the «(24)»). Write claims about past work only as the seller stated them, and don't promise that client work appears in the gallery unless the seller confirmed they have permission to show it.

Lead with the copy-ready fields and keep your own commentary short: a line or two before the fields, and after them only the checker result, the numbers to confirm, and the next step. Sellers copy from the answer, so long explanations between fields get in the way.

When you rewrite a seller's text (review or fix modes), the rewrite must pass the same rules as the original: run the checker on your rewrite too, since it's easy to reintroduce a price or a vague promise while rephrasing.

Keep the description free of features and deliverables lists when the form has separate fields for them, so the same text doesn't appear three times. Avoid emojis in the description beyond one or two; plain text reads as more professional and some counters treat emoji as two characters.

## Check before handing over

Run the checker on every service you write or review:

```bash
python3 scripts/check_service.py service.json
```

`service.json` holds the fields (see the docstring at the top of the script for the format). The script counts characters per paragraph and per list title, finds empty list items, prices outside the price field, contact details, exaggerations, emoji, missing numbers in the base scope, and add-on mentions with no matching add-on. Fix every ❌ before handing the text over, and explain any ⚠️ you chose to keep.

If you can't run scripts, do the same checks by hand and say that you counted manually.

## Principles behind the rules

These come from the mistakes in the real case. Use them to judge situations the rules don't cover:

1. **A reviewer approves what they can verify.** Numbers, formats and limits are verifiable; adjectives are not.
2. **The price lives in one place.** Anywhere else it can contradict the price field after a change, so Khamsat forbids it.
3. **Every field must agree with every other field.** A buyer who reads "متوفر كتطوير" and can't find the add-on stops trusting the rest.
4. **Sell what exists.** Offering something you haven't built turns the first order into a risk for you and a bad review.
5. **Label demos as demos.** Honest samples beat impressive fake ones, and a "demo" tag doesn't scare serious buyers.
6. **The cover shows the product.** Title, price and pitch have their own fields.

See `references/worked-example.md` for the full before/after of the service this skill came from.
