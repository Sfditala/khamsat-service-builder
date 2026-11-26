<div align="center">

# Khamsat Service Builder

**A Claude skill that writes, reviews and fixes [Khamsat](https://khamsat.com) services so they get approved on the first review.**

[![Claude Skill](https://img.shields.io/badge/Claude-Skill-D97757)](#installation)
[![Output: Arabic](https://img.shields.io/badge/output-Arabic-2EA44F)](#how-it-works)
[![Tests](https://img.shields.io/badge/tests-21%2F21-brightgreen)](#results)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

[Overview](#overview) · [How it works](#how-it-works) · [Results](#results) · [Installation](#installation) · [Checker](#the-checker) · [Contributing](#contributing)

</div>

---

## Overview

[Khamsat](https://khamsat.com) is the largest Arabic marketplace for freelance micro-services. Every new service goes through a manual review, and many sellers are rejected for rules that are not obvious from the outside.

This skill was built from a real case: an AI-agents service that was rejected twice before it was approved. It packages the actual rejection messages, the form errors, and the fixes that worked, so Claude can guide any seller, in any category, to a service that passes review and is clear enough for buyers to order.

## How it works

The skill picks a mode from what the seller asks for:

| Mode | Trigger | Output |
|---|---|---|
| **Build** | "I want to sell logo design on Khamsat" | Asks short multiple-choice questions, then writes every form field, ready to paste |
| **Review** | The seller pastes a draft service | Ranked list of likely rejection causes, each with replacement text |
| **Fix** | The seller pastes a rejection message | What the reviewer meant, and corrected text for every affected field |
| **Cover & gallery** | Questions about images | What the cover may and may not contain, and a gallery order |
| **First clients** | Questions about pricing and getting orders | Entry pricing, buyer requests, and when to raise prices |

All text meant for Khamsat is written in Arabic. The conversation follows the seller's own language and dialect.

<p align="center">
  <img src="docs/demo-questions.png" width="440" alt="The skill asking a seller a multiple-choice question about the base order">
  <br>
  <sub>The skill collects the facts it needs through tap-to-answer questions, with a recommended option first.</sub>
</p>

### Evidence levels

Khamsat does not publish a complete rulebook, so every rule in the skill is labeled by how it is known:

| Label | Meaning |
|---|---|
| ✅ **Tested** | Quoted from a real Khamsat rejection email or form error |
| 📋 **Observed** | Seen on the marketplace in November 2026; may change |
| 💡 **Recommendation** | General good practice, not confirmed by Khamsat |

### Core rules (✅ tested)

| Rejection or form error | Meaning | Fix |
|---|---|---|
| «نرجو تحديد حجم العمل الذي ستقدمه ومواصفاته مقابل الخدمة الأساسية» | The base scope is not defined | State the base order in numbers: quantity, revisions, formats, delivery days |
| «نرجو تحديد السعر في الخانة المخصصة فقط» | A price appears outside the price field | Remove every price from text fields and images |
| «نرجو رفع صورة غلاف لا تتضمن عنوان الخدمة أو سعرها أو وصفها» | The cover contains the title, price or description | The cover shows the product, not the pitch |
| Paragraph exceeds 900 characters | Description length limit | Keep each paragraph, and ideally the whole description, under 900 characters |
| List-item title exceeds 60 characters / item has no content | Features and deliverables limits | Short title, details in the content field |

## Results

The skill was tested on three services from categories other than the original one. Each prompt was run with and without the skill and graded against fixed assertions.

| Test case | With skill | Without skill |
|---|:---:|:---:|
| Build a new logo-design service | **8/8** | 2/8 |
| Review a flawed translation service | **8/8** | 5/8 |
| Fix a service rejected for price and cover | **5/5** | 5/5 |
| **Total** | **21/21** | **12/21** |

Without the skill, Claude reintroduced prices into the description, recommended putting the service title on the cover, and omitted required fields: the same mistakes behind the original rejections. Test cases are in [`evals/`](evals/).

## Installation

### Claude.ai and the Claude app

1. Download [`khamsat-service-builder.skill`](https://github.com/Sfditala/khamsat-service-builder/raw/main/khamsat-service-builder.skill).
2. Go to **Settings → Capabilities** and make sure **Code execution** is enabled.
3. Under **Skills**, select **Upload skill** and choose the downloaded file.
4. Start a new chat, for example: *"بدي أعمل خدمة تصميم شعارات على خمسات"* ("I want to create a logo-design service on Khamsat").

### Claude Code

```bash
git clone https://github.com/Sfditala/khamsat-service-builder ~/.claude/skills/khamsat-service-builder
```

Menu names may differ slightly between app versions.

## The checker

The skill runs [`scripts/check_service.py`](scripts/check_service.py) on every service it writes or reviews. It can also be used on its own:

```bash
python3 scripts/check_service.py service.json
```

It reports:

- Character counts against the form limits
- Prices outside the price field, including in image text
- Off-platform contact details: phone numbers, emails, links, social handles
- Unverifiable claims such as «100%», «مضمون» and «غير محدود»
- A base scope with no numbers
- Empty list items
- Add-ons mentioned in the text that are missing from the add-on list

The input format is documented at the top of the script. Findings are marked ❌ (likely rejection), ⚠️ (risky) or ✅ (passed).

## Repository structure

```
khamsat-service-builder/
├── SKILL.md                     # Workflow and the five modes
├── references/
│   ├── review-rules.md          # Rejection reasons and fixes, with evidence levels
│   ├── form-fields.md           # The submission form, field by field, with limits
│   ├── cover-and-gallery.md     # Cover and gallery rules
│   ├── first-clients.md         # Pricing and the first 30 days
│   └── worked-example.md        # The original service: rejected twice, then approved
├── scripts/
│   └── check_service.py         # Pre-submission checker
├── evals/                       # Test cases and grading assertions
├── docs/                        # README assets
└── khamsat-service-builder.skill
```

## Contributing

Contributions are welcome, especially new rejection reasons.

- **New rejection reason:** [open an issue](https://github.com/Sfditala/khamsat-service-builder/issues) with the exact message text, the category, and what fixed it. A rule moves from 💡 to ✅ only when a real message supports it.
- **Checker improvements:** open a pull request with a test input that shows the case.

## Disclaimer

This project is not affiliated with Khamsat or Hsoub. Khamsat's review rules can change at any time; always check the platform's [terms of use](https://khamsat.com/terms).

## License

[MIT](LICENSE) © 2026 Tala Al Safadi

---

<div align="center">
<sub>Built by <b>Eng.Tala Al Safadi</b> · AI Engineer, AI Agents & Automation</sub>
</div>
