"""Self-check the actual state of fresh, local practice repositories."""
import re
from studio import studio


def check_1_1(lab, solve):
    lab.write("notes.txt", "hello\n")
    lab.write("scratch.txt", "test\n")
    answer = solve(lab)
    if answer is NotImplemented:
        return NotImplemented
    assert lab.git("ls-tree", "-r", "--name-only", "HEAD") == "notes.txt", "فقط notes.txt باید در Commit باشد."
    assert lab.blob("HEAD:notes.txt") == b"hello\n", "متن اولیهٔ یادداشت را بدون تغییر Commit کنید."
    assert lab.git("show", "-s", "--format=%s") == "Start notes", "Commit Message را بررسی کنید."
    assert lab.git("rev-list", "--count", "HEAD") == "1", "یک Commit کافی است."
    return True


def check_1_2(lab, solve):
    lab.record("menu.txt", "tea\n", "Initial menu")
    lab.record("hours.txt", "8\n", "Initial hours")
    lab.write("menu.txt", "tea and coffee\n")
    lab.write("hours.txt", "9\n")
    head = lab.git("rev-parse", "HEAD")
    answer = solve(lab)
    if answer is NotImplemented:
        return NotImplemented
    assert lab.git("diff", "--cached", "--name-only") == "menu.txt", "Index باید فقط تغییر منو را ببیند."
    assert lab.git("diff", "--name-only") == "hours.txt", "ساعت باید فقط در Working Tree تغییر کرده باشد."
    assert lab.git("rev-parse", "HEAD") == head, "HEAD نباید جابه‌جا شود."
    assert lab.blob(":menu.txt") == b"tea and coffee\n", "متن اولیهٔ ویرایش منو در Index نیست."
    assert lab.path("hours.txt").read_bytes() == b"9\n", "ویرایش ساعت را عوض نکنید."
    return True


def check_1_3(lab, solve):
    lab.record("notes.txt", "OLD\n", "Initial note")
    lab.write("notes.txt", "NEW\n")
    lab.git("add", "notes.txt")
    answer = solve(lab)
    if answer is NotImplemented:
        return NotImplemented
    assert lab.git("show", ":notes.txt") == "OLD", "مقدار Index هنوز تغییر دارد."
    assert lab.path("notes.txt").read_text(encoding="utf-8").strip() == "NEW", "ویرایش محلی باید بماند."
    return True


def check_2_1(lab, solve):
    lab.record("hello", "hello\n", "Start")
    answer = solve(lab)
    if answer is NotImplemented:
        return NotImplemented
    assert lab.git("config", "--local", "--get", "user.name") == "Sara", "نام محلی درست نیست."
    assert lab.git("config", "--local", "--get", "user.email") == "sara@example.org", "Email محلی را بررسی کنید."
    return True


def check_2_2(lab, solve):
    lab.record("readme", "A\n", "Initial")
    lab.init("mirror")
    lab.record("readme", "B\n", "Published", repo="mirror")
    answer = solve(lab)
    if answer is NotImplemented:
        return NotImplemented
    assert lab.git("remote", "get-url", "origin") == "../mirror", "نام و مسیر Remote را کنترل کنید."
    assert lab.git("show", "origin/main:readme") == "B", "شاخهٔ Remote دریافت نشده است."
    assert lab.git("show", "HEAD:readme") == "A", "Fetch نباید History محلی را ادغام کند."
    return True


def check_2_3(lab, solve):
    lab.record("menu.txt", "tea", "Start")
    answer = solve(lab)
    if answer is NotImplemented:
        return NotImplemented
    body = lab.git("show", "HEAD:README.md")
    assert body.splitlines()[0].strip() == "# Cafe", "عنوان اصلی درست نیست."
    for heading in ("Install", "Usage"):
        assert re.search(rf"(?m)^## {heading}\s*\n(?!#)\S+", body), "زیر هر Heading یک راهنما بنویسید."
    return True


def check_3_1(lab, solve):
    lab.record("readme.txt", "start", "Start")
    lab.git("switch", "-c", "feature/menu")
    lab.record("menu.txt", "tea", "Menu")
    lab.git("switch", "main")
    answer = solve(lab)
    if answer is NotImplemented:
        return NotImplemented
    assert lab.git("branch", "--show-current") == "main", "باید روی main باشید."
    assert lab.git("rev-parse", "HEAD") == lab.git("rev-parse", "feature/menu"), "دو Ref باید دقیقاً برابر شوند."
    assert lab.git("rev-list", "--count", "HEAD") == "2", "نباید Merge Commit تازه ساخته شود."
    return True


def check_3_2(lab, solve):
    lab.record("start.txt", "root", "Start")
    lab.git("switch", "-c", "feature")
    lab.record("tea.txt", "tea", "Add tea")
    lab.git("switch", "main")
    lab.record("coffee.txt", "coffee", "Add coffee")
    lab.git("switch", "feature")
    answer = solve(lab)
    if answer is NotImplemented:
        return NotImplemented
    assert lab.git("branch", "--show-current") == "feature", "Branch فعال باید feature باشد."
    assert lab.git("show", "-s", "--format=%P") == lab.git("rev-parse", "main"), "فقط یک Parent و برابر main لازم است."
    assert lab.git("show", "HEAD:tea.txt") == "tea", "تغییر feature باید حفظ شود."
    return True


def check_4_1(lab, solve):
    lab.record("start", "cafe", "Start")
    lab.git("switch", "-c", "topic")
    lab.record("tea", "tea", "Tea")
    lab.record("water", "water", "Water")
    lab.git("switch", "main")
    answer = solve(lab)
    if answer is NotImplemented:
        return NotImplemented
    assert lab.git("rev-list", "--count", "main") == "2", "یک Commit جدید در main لازم است."
    assert lab.git("diff", "main", "topic") == "", "محتوای نهایی باید یکی باشد."
    assert lab.git("show", "-s", "--format=%s", "main") == "Add drinks", "پیام Commit را کنترل کنید."
    return True


def check_4_2(lab, solve):
    lab.record("readme", "start", "Start")
    answer = solve(lab)
    if answer is NotImplemented:
        return NotImplemented
    body = lab.git("show", "HEAD:.github/ISSUE_TEMPLATE/feature.md")
    parts = body.split("---", 2)
    assert len(parts) == 3 and not parts[0].strip(), "Front Matter باید در ابتدای File قرار بگیرد."
    for item in ("name", "about"):
        assert re.search(rf"(?m)^{item}:[ \t]+\S", parts[1]), "کلیدهای name و about ضروری‌اند."
    assert "## " in parts[-1], "برای شرح مسئله Heading اضافه کنید."
    return True


def check_5_1(lab, solve):
    lab.record("readme", "start", "Start")
    answer = solve(lab)
    if answer is NotImplemented:
        return NotImplemented
    config = lab.git("show", "HEAD:.github/workflows/test.yml")
    for phrase in ("on:", "push", "jobs:", "runs-on: ubuntu-latest", "steps:", "actions/checkout@v7", "run: python -m unittest"):
        assert phrase in config, "قسمت جاافتاده: " + phrase
    return True


def check_5_2(lab, solve):
    lab.record("limit", "40", "Start")
    lab.record("limit", "400", "Wrong limit")
    lab.git("tag", "-a", "v1.0.0", "-m", "Original release")
    old = lab.git("rev-parse", "v1.0.0")
    answer = solve(lab)
    if answer is NotImplemented:
        return NotImplemented
    assert lab.git("show", "v1.0.1:limit") == "40", "نسخهٔ اصلاحی باید مقدار ۴۰ داشته باشد."
    assert lab.git("cat-file", "-t", "v1.0.1") == "tag", "از Annotated Tag استفاده کنید."
    assert lab.git("rev-parse", "v1.0.0") == old, "Tag قدیمی را جابه‌جا نکنید."
    assert lab.git("rev-list", "--count", "HEAD") == "3", "History اصلی باید حفظ شود."
    return True


def check_6_1(lab, solve):
    lab.record("price.py", "price = 40\n", "Start")
    original = lab.blob("HEAD:price.py")
    answer = solve(lab)
    if answer is NotImplemented:
        return NotImplemented
    expected = b"# SPDX-License-Identifier: MIT\n" + original
    assert lab.blob("HEAD:price.py") == expected, "فقط سطر SPDX را اضافه کنید؛ بقیهٔ کد باید دقیقاً حفظ شود."
    return True


def check_6_2(lab, solve):
    lab.record("a.txt", "same\n", "First file")
    lab.record("b.txt", "same\n", "Second file")
    answer = solve(lab)
    if answer is NotImplemented:
        return NotImplemented
    expected = lab.git("rev-parse", "HEAD:a.txt")
    assert answer == (expected, expected), "دو شناسه را از خود Git بخوانید و در یک Tuple بدهید."
    return True


def check_6_3(lab, solve):
    lab.record("base.txt", "base", "Start")
    lab.git("switch", "-c", "experiment")
    lab.record("fix.txt", "accepted", "Useful change")
    lab.record("draft.txt", "draft", "Experiment")
    lab.git("switch", "main")
    lab.record("news.txt", "current", "Publish news")
    answer = solve(lab)
    if answer is NotImplemented:
        return NotImplemented
    assert lab.git("branch", "--show-current") == "main", "تغییر باید روی main باشد."
    assert lab.git("show", "HEAD:fix.txt") == "accepted", "تغییر هدف را نگرفته‌اید."
    assert not lab.path("draft.txt").exists(), "تغییر دوم نباید منتقل شود."
    assert lab.git("rev-list", "--count", "HEAD") == "3", "تنها یک Commit مجاز است."
    return True


CHECKS = {
    "1.1": check_1_1,
    "1.2": check_1_2,
    "1.3": check_1_3,
    "2.1": check_2_1,
    "2.2": check_2_2,
    "2.3": check_2_3,
    "3.1": check_3_1,
    "3.2": check_3_2,
    "4.1": check_4_1,
    "4.2": check_4_2,
    "5.1": check_5_1,
    "5.2": check_5_2,
    "6.1": check_6_1,
    "6.2": check_6_2,
    "6.3": check_6_3,
}


def run_exercise(key, solve):
    if not __debug__:
        raise RuntimeError("Use Python without -O for the Git exercises")
    try:
        with studio() as lab:
            result = CHECKS[key](lab, solve)
            if result is NotImplemented:
                print("هنوز پاسخی ننوشته‌اید؛ بدنهٔ solve را کامل کنید.")
                return None
    except Exception as exc:
        print(f"{type(exc).__name__}: {exc}")
        return False
    print("✓ وضعیت نهایی Repository با شرط‌های تمرین سازگار است.")
    return True
