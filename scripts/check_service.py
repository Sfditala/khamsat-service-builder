#!/usr/bin/env python3
"""Check a Khamsat service draft before submitting it for review.

Usage:
    python3 check_service.py service.json
    python3 check_service.py --text description.txt     # description only

service.json (every key optional; check what you have):
{
  "title": "...",
  "description": "...",                 # paragraphs separated by a blank line
  "features":     [{"title": "...", "content": "..."}],
  "deliverables": [{"title": "...", "content": "..."}],
  "addons":       [{"title": "...", "price": 15, "days": 1}],
  "instructions": "...",
  "keywords":     ["...", "..."],
  "image_texts":  ["text visible on the cover", "text on image 2"]   # optional
}

Output: one line per finding.
  ❌ = very likely to cause a rejection or a form error (fix before submitting)
  ⚠️ = risky or inconsistent (fix, or know why you keep it)
  ✅ = check passed
Exit code 1 when there is at least one ❌.

Limits come from real Khamsat form errors (Nov 2026): 900 characters per
description paragraph, 60 characters per list-item title, list items need content.
"""
import json
import re
import sys

PARA_LIMIT = 900
LIST_TITLE_LIMIT = 60
TITLE_SOFT_LIMIT = 70

PRICE_RE = re.compile(
    r"(\$\s*\d|\d[\d.,]*\s*\$|\d[\d.,]*\s*(دولار|دولارات|USD|usd|ريال|جنيه)|\bUSD\b|دولار|بسعر\s*\d|السعر\s*[:：]?\s*\d)"
)
CONTACT_RES = [
    ("رابط", re.compile(r"(https?://|www\.|\b[\w-]+\.(com|net|org|io|me|sa|ae|eg)\b)", re.I)),
    ("بريد إلكتروني", re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")),
    ("رقم هاتف", re.compile(r"(\+?\d[\d\s-]{8,}\d)")),
    ("حساب تواصل", re.compile(r"(?<![\w.])@[A-Za-z_][\w.]{2,}")),
    ("رابط مراسلة", re.compile(r"(wa\.me|t\.me|m\.me)", re.I)),
    ("دعوة للتواصل خارج المنصة", re.compile(r"(تواصل\s+(معي|معنا)\s+(على|عبر)\s+(واتساب|الواتس|تيليجرام|التلغرام|الإيميل|البريد|انستغرام|فيسبوك))")),
]
HYPE_RE = re.compile(r"(الأفضل|أفضل|رقم\s*1|رقم واحد|100\s*%|١٠٠\s*٪|مضمون|مضمونة|بلا حدود|غير محدود|غير محدودة|لا محدود|حتى تكون راضي|حتى ترضى|حتى الرضا)")
EMOJI_RE = re.compile("[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF]")
NUM_RE = re.compile(r"[0-9٠-٩]+|واحد|واحدة|اثنين|اثنان|ثلاث|أربع|خمس|ست|سبع|ثمان|تسع|عشر")
ADDON_HINT_RE = re.compile(r"(كتطوير|كتطويرات|في التطويرات|ضمن التطويرات|تطوير إضافي)")

findings = []


def add(level, msg):
    findings.append((level, msg))


def n(text):
    return len(text)


def scan_common(label, text):
    if not text:
        return
    prices = sorted(set(m.group(0).strip() for m in PRICE_RE.finditer(text)))
    if prices:
        add("❌", f"{label}: فيه سعر {'، '.join('«'+p+'»' for p in prices)}. السعر يُكتب في خانته فقط (سبب رفض مجرَّب).")
    for name, rx in CONTACT_RES:
        m = rx.search(text)
        if m:
            add("❌", f"{label}: فيه {name} «{m.group(0).strip()}». ممنوع التواصل خارج خمسات.")
    hype = sorted(set(m.group(0) for m in HYPE_RE.finditer(text)))
    if hype:
        add("⚠️", f"{label}: مبالغات غير قابلة للتحقق: {'، '.join('«'+h+'»' for h in hype)}. استبدلها بحقائق قابلة للقياس.")


def check_title(title):
    if not title:
        return
    c = n(title)
    lvl = "⚠️" if c > TITLE_SOFT_LIMIT else "✅"
    add(lvl, f"العنوان: {c} حرف" + (" (طويل؛ تأكد من عدّاد النموذج)" if lvl == "⚠️" else ""))
    scan_common("العنوان", title)
    vague = re.search(r"(كل ما تحتاج|أي شيء|حلول متكاملة|ينجز مهامك|جميع)", title)
    if vague:
        add("⚠️", f"العنوان: وعد واسع «{vague.group(0)}» قد لا يطابق نطاق الخدمة الأساسية.")


def check_description(desc):
    if not desc:
        return
    paras = [p for p in re.split(r"\n\s*\n", desc.strip()) if p.strip()]
    total = n(desc.strip())
    over = [(i + 1, n(p)) for i, p in enumerate(paras) if n(p) > PARA_LIMIT]
    for i, c in over:
        add("❌", f"الوصف: الفقرة {i} فيها {c} حرف (الحد {PARA_LIMIT}).")
    if not over:
        add("✅", f"الوصف: {len(paras)} فقرات، أطولها {max(n(p) for p in paras)} حرف.")
    if total > PARA_LIMIT:
        add("⚠️", f"الوصف كله {total} حرف. إذا لصقته دفعة واحدة قد يعتبره المحرر فقرة واحدة فوق {PARA_LIMIT}؛ الصقه فقرة فقرة أو اختصره.")
    else:
        add("✅", f"الوصف كله {total} حرف (أقل من {PARA_LIMIT}).")
    scan_common("الوصف", desc)
    scope_text = PRICE_RE.sub(" ", desc)
    for _, rx in CONTACT_RES:
        scope_text = rx.sub(" ", scope_text)
    nums = NUM_RE.findall(scope_text)
    if len(nums) < 3:
        add("❌", "الوصف: لا يحدد حجم العمل بأرقام (كمية، تعديلات، صيغ، أيام). سبب رفض مجرَّب: «نرجو تحديد حجم العمل».")
    else:
        add("✅", f"الوصف: فيه {len(nums)} رقماً/عدداً يحدد النطاق.")
    emojis = EMOJI_RE.findall(desc)
    if len(emojis) > 2:
        add("⚠️", f"الوصف: {len(emojis)} إيموجي. الأفضل 0–2؛ بعض العدّادات تحسب الإيموجي حرفين.")


def check_list(label, items):
    if items is None:
        return
    if not items:
        add("⚠️", f"{label}: القائمة فارغة.")
        return
    ok = True
    for i, it in enumerate(items, 1):
        t = (it.get("title") or "").strip()
        c = (it.get("content") or "").strip()
        if not t and not c:
            add("❌", f"{label}: العنصر {i} فارغ تماماً. احذفه (خطأ مجرَّب: «أحد عناصر القائمة بلا محتوى»).")
            ok = False
            continue
        if n(t) > LIST_TITLE_LIMIT:
            add("❌", f"{label}: عنوان العنصر {i} فيه {n(t)} حرف (الحد {LIST_TITLE_LIMIT}): «{t}»")
            ok = False
        if not c:
            add("❌", f"{label}: العنصر {i} «{t}» بلا محتوى (خطأ مجرَّب).")
            ok = False
        scan_common(f"{label} {i}", t + " " + c)
    if ok:
        add("✅", f"{label}: {len(items)} عناصر، كل العناوين ≤ {LIST_TITLE_LIMIT} ولها محتوى.")


def check_addons(addons):
    if addons is None:
        return
    if not addons:
        add("⚠️", "التطويرات: لا يوجد أي تطوير. التطويرات هي مكان رفع قيمة الطلب.")
        return
    for i, a in enumerate(addons, 1):
        t = (a.get("title") or "").strip()
        if not t:
            add("❌", f"التطوير {i}: بلا عنوان.")
            continue
        if PRICE_RE.search(t):
            add("❌", f"التطوير {i}: السعر مكتوب في العنوان «{t}». ضعه في خانة السعر فقط.")
        for name, rx in CONTACT_RES:
            if rx.search(t):
                add("❌", f"التطوير {i}: فيه {name}.")
        if a.get("price") in (None, ""):
            add("⚠️", f"التطوير {i} «{t}»: بلا سعر.")
    add("✅", f"التطويرات: {len(addons)}.")


def check_consistency(data):
    addons = data.get("addons") or []
    texts = [("الوصف", data.get("description") or "")]
    for key, label in (("features", "المميزات"), ("deliverables", "ما سيستلمه المشتري")):
        for i, it in enumerate(data.get(key) or [], 1):
            texts.append((f"{label} {i}", (it.get("title") or "") + " " + (it.get("content") or "")))
    for label, t in texts:
        if ADDON_HINT_RE.search(t) and not addons:
            add("❌", f"{label}: يذكر شيئاً «كتطوير» ولا توجد أي تطويرات في القائمة.")
    if addons:
        names = " | ".join(a.get("title", "") for a in addons)
        add("ℹ️", "قارن يدوياً: كل شيء مذكور كتطوير في الوصف أو المميزات أو ما سيستلمه أو الصور يجب أن يكون واحداً من هذه: " + names)


def check_images(texts):
    for i, t in enumerate(texts or [], 1):
        label = "الغلاف" if i == 1 else f"الصورة {i}"
        if PRICE_RE.search(t):
            add("❌", f"{label}: فيها سعر. ممنوع (سبب رفض مجرَّب).")
        for name, rx in CONTACT_RES:
            if rx.search(t):
                add("❌", f"{label}: فيها {name}.")
    if texts:
        add("ℹ️", "الغلاف: تأكد بعينك أنه لا يحتوي عنوان الخدمة ولا جملة تصفها (سبب رفض مجرَّب).")


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        sys.exit(2)
    if args[0] == "--text":
        data = {"description": open(args[1], encoding="utf-8").read()}
    else:
        data = json.load(open(args[0], encoding="utf-8"))
    check_title(data.get("title"))
    check_description(data.get("description"))
    check_list("المميزات", data.get("features"))
    check_list("ما سيستلمه المشتري", data.get("deliverables"))
    check_addons(data.get("addons"))
    if data.get("instructions"):
        add("✅", f"تعليمات المشتري: {n(data['instructions'])} حرف.")
        scan_common("تعليمات المشتري", data["instructions"])
    if data.get("keywords"):
        add("✅", f"الكلمات المفتاحية: {len(data['keywords'])}.")
    check_consistency(data)
    check_images(data.get("image_texts"))
    order = {"❌": 0, "⚠️": 1, "ℹ️": 2, "✅": 3}
    for lvl, msg in sorted(findings, key=lambda f: order[f[0]]):
        print(f"{lvl} {msg}")
    errors = sum(1 for f in findings if f[0] == "❌")
    print(f"\nالنتيجة: {errors} مشكلة تمنع القبول." if errors else "\nالنتيجة: لا مشاكل تمنع القبول.")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
