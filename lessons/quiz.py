"""
بررسی خودکار پرسش‌های پایان درس‌های مسیر Git و GitHub

پاسخ درست هر پرسش به‌صورت هش ذخیره شده تا با نگاه کردن به این فایل لو نرود
"""

import hashlib

ANSWER_KEYS = {
    "1.1": ["d56dc87b0ebaa771", "a7bfe292ce765fde", "299a03da8a33099c", "a5d10c5bee157bde", "72469998c78c9b98"],
    "1.2": ["888a560c78352f2b", "f016cf1eedf372b0", "850be9a95c9ce14b", "a3aba179c8a90310", "8472d85f3cfc34f9"],
    "1.3": ["95b91804210355b7", "3aeb7c892b0b6803", "68ea4d3c896accdb", "5d248d04674304fd", "09df9ce79f3ffd99"],
}

_DIGITS = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789")


def _normalize(value):
    if value is None:
        return None
    text = str(value).strip().translate(_DIGITS)
    return text if text.isdigit() else None


def _digest(lesson, number, answer):
    return hashlib.sha256(f"jozveh:{lesson}:{number}:{answer}".encode("utf-8")).hexdigest()[:16]


def check_answers(lesson, answers):
    """پاسخ‌های شما را با کلید درس مقایسه می‌کند و امتیازتان را نشان می‌دهد"""
    keys = ANSWER_KEYS[lesson]
    correct = 0
    for number, expected in enumerate(keys, start=1):
        given = _normalize(answers.get(number))
        if given is None:
            print(f"⬜ پرسش {number}: هنوز پاسخ نداده‌اید")
        elif _digest(lesson, number, given) == expected:
            correct += 1
            print(f"✅ پرسش {number}: درست")
        else:
            print(f"❌ پرسش {number}: نادرست؛ دوباره فکر کنید")
    print()
    print(f"🏁 امتیاز شما: {correct} از {len(keys)}")
