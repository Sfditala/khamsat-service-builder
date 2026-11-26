# Khamsat Service Builder · مساعد خدمات خمسات

A Claude skill that writes, reviews and fixes services for [Khamsat](https://khamsat.com) so they pass review on the first try.

> Built from a real case: my first Khamsat service was rejected twice, then approved. Every rejection reason, form error and fix is inside this skill.
> **// Eng.Tala Al Safadi**, AI Engineer · AI Agents & Automation

---

## بالعربي

### شو بتعمل؟
مهارة لـ Claude بتساعدك تكتب خدمتك على خمسات بالشكل اللي بيقبله فريق المراجعة، وبتجيبلك أول عملاء.

قوليلها شو بدك، وهي بتعرف شو تعمل:

| بتكتبلها | بتعملك |
|---|---|
| «بدي أعمل خدمة تصميم شعارات» | بتسألك 5 أسئلة قصيرة، وبتطلعلك كل حقول الخدمة جاهزة للنسخ: العنوان، والوصف، والمميزات، وما سيستلمه المشتري، والتطويرات، وتعليمات المشتري، والكلمات المفتاحية |
| «راجعيلي خدمتي قبل ما أرسلها» | تقرير بالمشاكل اللي ممكن ترفض خدمتك، ونص بديل جاهز لكل مشكلة |
| بتلصقي رسالة الرفض | بتشرحلك شو قصد المراجع، وبتعدّل كل الحقول المتأثرة |
| «شو أحط بالغلاف؟» | الممنوع والمسموح في صورة الغلاف، وترتيب صور المعرض |
| «كيف أجيب أول عميل؟» | تسعير البداية، والتقديم على الطلبات، ومتى ترفعي السعر |

### ليش تثقي فيها؟
كل نصيحة فيها عليها مستوى ثقة:
- **✅ مجرَّب:** من رسالة رفض حقيقية أو خطأ حقيقي في نموذج خمسات.
- **📋 مرصود:** من السوق في نوفمبر 2026، وممكن يتغير.
- **💡 توصية:** خبرة عامة، مش قاعدة رسمية.

وفيها **فاحص آلي** (`scripts/check_service.py`) بيعد الأحرف، وبيلقط الأسعار والأرقام والروابط الممنوعة، وبيكشف التناقضات قبل ما تضغطي «إرسال».

### كيف تثبّتيها؟

**على Claude.ai أو تطبيق Claude (الأسهل):**
1. حمّلي ملف [`khamsat-service-builder.skill`](https://github.com/Sfditala/khamsat-service-builder/raw/main/khamsat-service-builder.skill) من هون.
2. افتحي Claude ← **Settings** ← **Capabilities**، وتأكدي إن **Code execution** مفعّل.
3. بنفس الصفحة، تحت **Skills**، اضغطي **Upload skill** واختاري الملف.
4. جرّبيها: «بدي أعمل خدمة تصميم شعارات على خمسات».

**على Claude Code:**
```bash
git clone https://github.com/Sfditala/khamsat-service-builder ~/.claude/skills/khamsat-service-builder
```

> أسماء القوائم ممكن تختلف شوي حسب نسخة التطبيق.

### أسباب الرفض الحقيقية اللي بتحميك منها
1. «نرجو تحديد حجم العمل الذي ستقدمه ومواصفاته مقابل الخدمة الأساسية»
2. «نرجو تحديد السعر في الخانة المخصصة فقط»
3. «نرجو رفع صورة غلاف لا تتضمن عنوان الخدمة أو سعرها أو وصفها»

وأخطاء النموذج: حد 900 حرف للفقرة، و60 حرفاً لعنوان عنصر القائمة، وعناصر القائمة لازم يكون إلها محتوى.

---

## English

### What it does
A skill for Claude that helps sellers on Khamsat, the largest Arab micro-services marketplace, publish services that get approved and ordered. It works in five modes: **build** a service from scratch, **review** a draft, **fix** after a rejection, plan the **cover & gallery**, and get **first clients**. Everything the seller pastes into Khamsat is written in Arabic.

### Why it's trustworthy
Each rule is labeled: **✅ tested** (from real rejection emails or form errors), **📋 observed** (market data, Nov 2026), **💡 recommendation**. The bundled checker counts characters against the real limits (900 per description paragraph, 60 per list-item title), and flags prices outside the price field, off-platform contact details, exaggerations, missing scope numbers and add-ons that are mentioned but don't exist.

### Install

**Claude.ai / Claude app (easiest):**
1. Download [`khamsat-service-builder.skill`](https://github.com/Sfditala/khamsat-service-builder/raw/main/khamsat-service-builder.skill).
2. In Claude, open **Settings → Capabilities** and make sure **Code execution** is on.
3. Under **Skills**, click **Upload skill** and pick the file.
4. Try it: "I want to sell logo design on Khamsat".

**Claude Code:**
```bash
git clone https://github.com/Sfditala/khamsat-service-builder ~/.claude/skills/khamsat-service-builder
```

> Menu names can differ slightly between app versions.

### Structure
```
khamsat-service-builder/
├── SKILL.md                      # workflow and modes
├── references/
│   ├── review-rules.md           # rejection reasons + fixes, with evidence levels
│   ├── form-fields.md            # the form, field by field, with limits
│   ├── cover-and-gallery.md      # what the cover may and may not show
│   ├── first-clients.md          # pricing and first 30 days
│   └── worked-example.md         # the real service: rejected twice, then approved
├── scripts/check_service.py      # pre-submission checker
└── evals/                        # test cases
```

### Contributing
Got a Khamsat rejection reason that isn't here? Open an issue with the exact message and what fixed it. Rules move from 💡 to ✅ only with a real message behind them.

### Disclaimer
Not affiliated with Khamsat or Hsoub. Khamsat's review rules can change; always check the platform's [terms](https://khamsat.com/terms).

License: MIT
