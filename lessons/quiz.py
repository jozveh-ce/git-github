"""
بررسی خودکار پرسش‌های پایان درس‌های مسیر Git و GitHub

پاسخ درست هر پرسش به‌صورت هش ذخیره شده تا با نگاه کردن به این فایل لو نرود
"""

import hashlib

ANSWER_KEYS = {
    "1.1": [
        "2f974733f7803081",
        "5d1c05f5899e4d69",
        "299a03da8a33099c",
        "a5d10c5bee157bde",
        "72469998c78c9b98"
    ],
    "1.2": [
        "be1ea45d880df7d1",
        "b20054248343dd7e",
        "03b131c16af499f1",
        "a3aba179c8a90310",
        "8472d85f3cfc34f9"
    ],
    "1.3": [
        "df428bbf39e48a3c",
        "1ab30552de01c791",
        "7a3db22b877d8859",
        "5d248d04674304fd",
        "7b32bae5174e29cb"
    ],
    "2.1": [
        "d37428edf304b194",
        "366c71db49cf207d",
        "87113c7b882fb113",
        "06e804079ccdaa7d",
        "e13735486dd60d02"
    ],
    "2.2": [
        "bc4a6854380e7ae9",
        "b9d2a86bb173c553",
        "3156d911073f0d9c",
        "5b62aa13e4bd9274",
        "73dd7e63e9520fba"
    ],
    "2.3": [
        "eafb893b00adb56d",
        "fc8df0effe556cc5",
        "c717cd6e0ec91570",
        "88554ab959ea7b43",
        "b815a5a466519bcf"
    ],
    "3.1": [
        "90120380068f60c7",
        "44845fc54b4b1e05",
        "fa865a1f726a4193",
        "1a3d3ed6d461c2d9",
        "c33cf810b1bd6e7b"
    ],
    "3.2": [
        "bc5f798e1ed0cd17",
        "b612e572c3336f6a",
        "8e32cf839c49fb2d",
        "eb5ae016e7433fee",
        "3abb6ba2299303ae"
    ],
    "4.1": [
        "99054e394a998146",
        "8d3b02aa36b7ef51",
        "846ff424e3100efa",
        "1f30477df9660294",
        "e6c541f4c6c9265d"
    ],
    "4.2": [
        "2f828a26d2f17284",
        "1669f7b25a6725ab",
        "a2b2b9d1ce0f2259",
        "bc055e863ac878eb",
        "265ddd40864121f9"
    ],
    "5.1": [
        "79a386c2021a38b0",
        "0cb8d92faa70919f",
        "79006808b8811686",
        "b8ce9de2d7745e0c",
        "a8ffcb9e7917546e"
    ],
    "5.2": [
        "aa004acada721f86",
        "adfa214031134a84",
        "78ba4f00b1f272cf",
        "7f8fa661f284241e",
        "11934852a4df4196"
    ],
    "6.1": [
        "2900b409c5ccccaa",
        "c1a9f6d378de8833",
        "aaa7e11e5cdc6c8c",
        "1c14bdef13f51348",
        "662355af778868a5"
    ],
    "6.2": [
        "dd064b8623f8e98c",
        "af24c756d2c0df83",
        "6102f37b4da20c6c",
        "fd04b24347f05b75",
        "a8cfcc7b014a3317"
    ],
    "6.3": [
        "7b49245df1b54227",
        "0d571bd046607b84",
        "f537cba5a2d04799",
        "b7e2f4277c173e05",
        "837f4cc763b124ec",
        "4874c4e7bb7c2bac"
    ]
}

EXAM_KEYS = {
    "exam-1": [
        "92c53f38289d2f36",
        "d1bf9e1776b55bef",
        "c19419792ee40fe4",
        "3be98cfe4a184add"
    ],
    "exam-2": [
        "c689f2a99e7f7de9",
        "fd35c83f64a749d1",
        "c44fcfa5e58cabf0",
        "17c8dcf61fe10dbf"
    ],
    "exam-3": [
        "5e0e13f23b4b231a",
        "09c8ed98835f6786",
        "00909f874cd92052",
        "8290637aaf7a4848"
    ],
    "exam-4": [
        "fbe1ad8ddeac3f68",
        "459aaac1c414e136",
        "0443b3b4735f4f68",
        "469ac61658feff82"
    ],
    "exam-5": [
        "ba9f8705a4983dcb",
        "b05704fb3650c663",
        "b5d5317930e4fe6c",
        "9fe7e65deda9920f"
    ],
    "exam-6": [
        "bdec7f97d8aad970",
        "df50a5c4c5635c30",
        "26b475801b7cda56",
        "d106dcd3832c479f"
    ]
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
    keys = EXAM_KEYS[lesson] if lesson.startswith("exam-") else ANSWER_KEYS[lesson]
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
