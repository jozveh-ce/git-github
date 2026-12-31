"""
بررسی خودکار پرسش‌های پایان درس‌های مسیر Git و GitHub

پاسخ درست هر پرسش به‌صورت هش ذخیره شده تا با نگاه کردن به این فایل لو نرود
"""

import hashlib

ANSWER_KEYS = {
    "1.1": ["d56dc87b0ebaa771", "7eafd08804dce5dd", "299a03da8a33099c", "765af6ac839c462f", "72469998c78c9b98"],
    "1.2": ["0bec092d66a62341", "f016cf1eedf372b0", "03b131c16af499f1", "15de1e1c37c269df", "a8da7f97b6e59e62"],
    "1.3": ["df428bbf39e48a3c", "972779c3bfebec17", "9ec5eb6676393ba6", "fb0e3fb429f87dbb", "7b32bae5174e29cb"],
    "2.1": ["77f24e9c2b8d573a", "df5141265a0b4e9d", "64c6b3f031739ba6", "687d3e84b2410a7f", "016d5832a7aee46f"],
    "2.2": ["a4d685a49ebd7dc1", "5a17ba2d0c26c8fe", "ec1f216758e43e8a", "9a48ef1d56f9486e", "7f89061af226f331"],
    "2.3": ["819cb360d5a139dc", "4a247c05bd601e09", "c717cd6e0ec91570", "1d4ed8e9f8de28a2", "a170c91119b4f76d"],
    "3.1": ["62f2fcd405065110", "cc67ad376334abc1", "251a626b5b8255e6", "4aa16c2839db4c00", "5481806efee44649"],
    "3.2": ["abb4282eeee121c4", "b612e572c3336f6a", "8e32cf839c49fb2d", "eb5ae016e7433fee", "f9597c10b4ed40ed"],
    "4.1": ["99054e394a998146", "6f2dde4eca11dd6c", "63e69ad9e916673e", "743d4ffa47adff8c", "7631edb222835355"],
    "4.2": ["59f5ce466b232427", "1669f7b25a6725ab", "a2b2b9d1ce0f2259", "83eaec0035e333f8", "265ddd40864121f9"],
    "5.1": ["79a386c2021a38b0", "0cb8d92faa70919f", "81794dce965e52a9", "abc9056f6ddf3523", "a8ffcb9e7917546e"],
    "5.2": ["a05680c36c308be9", "adfa214031134a84", "bbabfd9de8fa228f", "edfb36360eb6d8bf", "d9ee19621f812b43"],
    "6.1": ["711ed78b2e56cf6b", "66ed9500b245dad4", "12f02eeca3d8fb7b", "bbfda497d59a4ba1", "9a430f8dbd02b69d"],
    "6.2": ["dd064b8623f8e98c", "30d9837cbe7d72c0", "afbbc1efb29277dc", "fd04b24347f05b75", "5aadce5b92ea9088"],
    "6.3": ["7b49245df1b54227", "0d571bd046607b84", "f537cba5a2d04799", "e7bf4571c828afd3", "837f4cc763b124ec", "57dd3e1917315d5d"],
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
