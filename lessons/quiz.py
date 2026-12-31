"""
بررسی خودکار پرسش‌های پایان درس‌های مسیر Git و GitHub

پاسخ درست هر پرسش به‌صورت هش ذخیره شده تا با نگاه کردن به این فایل لو نرود
"""

import hashlib

ANSWER_KEYS = {
    "1.1": ["d56dc87b0ebaa771", "a7bfe292ce765fde", "299a03da8a33099c", "a5d10c5bee157bde", "72469998c78c9b98"],
    "1.2": ["888a560c78352f2b", "f016cf1eedf372b0", "850be9a95c9ce14b", "a3aba179c8a90310", "8472d85f3cfc34f9"],
    "1.3": ["95b91804210355b7", "3aeb7c892b0b6803", "68ea4d3c896accdb", "5d248d04674304fd", "09df9ce79f3ffd99"],
    "2.1": ["04268ce0bfee9aa4", "bab2a03a738c6c52", "64c6b3f031739ba6", "687d3e84b2410a7f", "e13735486dd60d02"],
    "2.2": ["0ee9b238856c4009", "d4b810ffabf91f06", "97e932f5f1152a22", "9a48ef1d56f9486e", "73dd7e63e9520fba"],
    "2.3": ["3a1f55ad7ca2ef4c", "9aa641593aa023fb", "dc63de847a4f1f33", "1d4ed8e9f8de28a2", "b815a5a466519bcf"],
    "3.1": ["5d444e5017ac72ea", "cc67ad376334abc1", "fa865a1f726a4193", "95ea8574b78c3899", "c33cf810b1bd6e7b"],
    "3.2": ["bc5f798e1ed0cd17", "2f53d3d8d45fc00d", "a6dba849cef153f0", "eb5ae016e7433fee", "42baf7c9bcbce2df"],
    "4.1": ["79f216f5b728c3b3", "6f2dde4eca11dd6c", "846ff424e3100efa", "d8c28bb95c719624", "e6c541f4c6c9265d"],
    "4.2": ["7ceeed4945e72e9f", "05b82b349051e857", "a2b2b9d1ce0f2259", "5ca0b122782353c6", "adf028ba967a4676"],
    "5.1": ["42ec564ebfa1acd6", "955a037a56657be5", "81794dce965e52a9", "5b72740ae2fa71de", "a8ffcb9e7917546e"],
    "5.2": ["8784e487dbf46647", "adfa214031134a84", "78ba4f00b1f272cf", "edfb36360eb6d8bf", "bcc9aba5ce301498"],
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
