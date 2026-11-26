<div align="center">

# Khamsat Service Builder

**A Claude skill that writes, reviews and fixes [Khamsat](https://khamsat.com) services so they get approved on the first review.**

**مهارة لـ Claude تكتب خدمتك على خمسات وتراجعها وتصلحها، لتنقبل من أول مراجعة.**

[![Claude Skill](https://img.shields.io/badge/Claude-Skill-D97757)](#install)
[![Arabic](https://img.shields.io/badge/output-Arabic-2EA44F)](#العربية)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![Tests](https://img.shields.io/badge/tests-21%2F21-brightgreen)](#results)

[English](#english) · [العربية](#العربية)

</div>

---

## English

### Why this exists

My first Khamsat service was rejected twice before it was approved. Each rejection named a rule that isn't obvious to new sellers. This skill packages those rules, the real rejection messages, and the fixes that worked, so other sellers don't have to learn them the hard way.

### What it does

| You say | The skill |
|---|---|
| "I want to sell logo design on Khamsat" | Asks a few tap-to-answer questions, then writes every form field, ready to paste |
| "Review my service before I submit" | Lists what would get it rejected, most serious first, with replacement text |
| *pastes a rejection message* | Explains what the reviewer meant and fixes every affected field |
| "What should my cover show?" | What the cover may and may not contain, and a gallery order |
| "How do I get my first client?" | Entry pricing, buyer requests, when to raise prices |

<p align="center"><img src="docs/demo-questions.png" width="420" alt="The skill asking a seller a multiple-choice question in Arabic"></p>

### How it stays honest

Khamsat doesn't publish a full rulebook, so every rule in the skill carries its evidence level:

| Label | Meaning |
|---|---|
| ✅ Tested | From a real Khamsat rejection email or form error |
| 📋 Observed | Seen on the market in November 2026; may change |
| 💡 Recommendation | General good practice, not confirmed by Khamsat |

### The rules it was built on (✅ tested)

| Rejection or error | Fix |
|---|---|
| «نرجو تحديد حجم العمل الذي ستقدمه ومواصفاته مقابل الخدمة الأساسية» | State the base scope with numbers: quantity, revisions, formats, days |
| «نرجو تحديد السعر في الخانة المخصصة فقط» | No price in any text field or image |
| «نرجو رفع صورة غلاف لا تتضمن عنوان الخدمة أو سعرها أو وصفها» | The cover shows the product, not the pitch |
| Paragraph over 900 characters | Keep each description paragraph, ideally the whole text, under 900 |
| List-item title over 60 characters / item without content | Short title, details in the content field |

### Results

Three test services from categories other than the original (logo design, translation, SEO writing), each run with and without the skill:

| Test | With skill | Without skill |
|---|---|---|
| Build a new logo-design service | **8/8** | 2/8 |
| Review a translation service | **8/8** | 5/8 |
| Fix after a price + cover rejection | **5/5** | 5/5 |
| **Total** | **21/21** | 12/21 |

Without the skill, Claude put prices back into the description, advised putting the service title on the cover, and skipped required fields: the same mistakes behind the original rejections.

### Install

**Claude.ai or the Claude app**
1. Download [`khamsat-service-builder.skill`](https://github.com/Sfditala/khamsat-service-builder/raw/main/khamsat-service-builder.skill).
2. Open **Settings → Capabilities** and make sure **Code execution** is on.
3. Under **Skills**, click **Upload skill** and choose the file.
4. Start a chat: *"بدي أعمل خدمة تصميم شعارات على خمسات"*.

**Claude Code**
```bash
git clone https://github.com/Sfditala/khamsat-service-builder ~/.claude/skills/khamsat-service-builder
```

Menu names can differ slightly between app versions.

### The checker

The skill runs `scripts/check_service.py` on every service it writes or reviews. You can run it yourself:

```bash
python3 scripts/check_service.py service.json
```

It counts characters against the form limits and flags prices outside the price field, contact details, exaggerations («100%», «مضمون», «غير محدود»), a base scope without numbers, empty list items, and add-ons that are mentioned but don't exist. The input format is documented at the top of the script.

### Repository structure

```
├── SKILL.md                     # workflow and the five modes
├── references/
│   ├── review-rules.md          # rejection reasons and fixes, with evidence levels
│   ├── form-fields.md           # the form, field by field, with limits
│   ├── cover-and-gallery.md     # cover and gallery rules
│   ├── first-clients.md         # pricing and the first 30 days
│   └── worked-example.md        # the original service: rejected twice, then approved
├── scripts/check_service.py     # pre-submission checker
├── evals/                       # test cases
└── khamsat-service-builder.skill
```

### Contributing

Got a Khamsat rejection reason that isn't covered? [Open an issue](https://github.com/Sfditala/khamsat-service-builder/issues) with the exact message and what fixed it. A rule moves from 💡 to ✅ only with a real message behind it.

---

## العربية

### ليش هاي المهارة؟

خدمتي الأولى على خمسات انرفضت مرتين قبل ما تنقبل. كل رفض كان بسبب قاعدة مش واضحة للبائع الجديد. جمعت هاي القواعد، ورسائل الرفض الحقيقية، والحلول اللي نجحت، بمهارة واحدة لـ Claude، عشان غيري ما يمر بنفس التجربة.

### شو بتعمل؟

| بتكتب | المهارة |
|---|---|
| «بدي أعمل خدمة تصميم شعارات على خمسات» | بتسألك أسئلة بتجاوب عليها بضغطة، وبتكتبلك كل حقول الخدمة جاهزة للنسخ |
| «راجعلي خدمتي قبل ما أرسلها» | بتطلّعلك اللي ممكن يرفض خدمتك، الأخطر أول، مع نص بديل جاهز |
| بتلصق رسالة الرفض | بتشرحلك شو قصد المراجع، وبتصلّح كل الحقول المتأثرة |
| «شو أحط بالغلاف؟» | الممنوع والمسموح بصورة الغلاف، وترتيب صور المعرض |
| «كيف أجيب أول عميل؟» | تسعير البداية، والتقديم على الطلبات، وإمتى ترفع السعر |

### كيف بتضل صادقة؟

خمسات ما بينشر كل قواعده، فكل قاعدة بالمهارة مكتوب جنبها مصدرها:
- **✅ مجرَّب:** من رسالة رفض أو خطأ حقيقي بنموذج خمسات.
- **📋 مرصود:** من السوق بنوفمبر 2026، وممكن يتغير.
- **💡 توصية:** خبرة عامة، مش قاعدة رسمية.

### التثبيت

**على Claude.ai أو تطبيق Claude:**
1. نزّل ملف [`khamsat-service-builder.skill`](https://github.com/Sfditala/khamsat-service-builder/raw/main/khamsat-service-builder.skill).
2. افتح **Settings ← Capabilities**، وتأكد إن **Code execution** مفعّل.
3. تحت **Skills** اضغط **Upload skill** واختار الملف.
4. افتح محادثة جديدة واكتب: «بدي أعمل خدمة تصميم شعارات على خمسات».

**على Claude Code:**
```bash
git clone https://github.com/Sfditala/khamsat-service-builder ~/.claude/skills/khamsat-service-builder
```

### النتائج

جربتها على 3 خدمات من مجالات غير مجالي (تصميم شعارات، ترجمة، مقالات SEO). مع المهارة: **21 من 21**. بدونها: 12 من 21، وClaude رجع وقع بنفس الأخطاء اللي رفضت خدمتي: سعر بالوصف، وعنوان على الغلاف، وحقول ناقصة.

### ساهم

عندك سبب رفض مش موجود هون؟ [افتح Issue](https://github.com/Sfditala/khamsat-service-builder/issues) بنص الرسالة الحرفي وشو اللي حلّها.

---

<div align="center">

Built by **Eng.Tala Al Safadi** · AI Engineer, AI Agents & Automation

Not affiliated with Khamsat or Hsoub. Review rules can change; check the [Khamsat terms](https://khamsat.com/terms).

[MIT License](LICENSE)

</div>
