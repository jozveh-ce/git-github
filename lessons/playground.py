"""
ابزار تمرین محلی گیت. فقط دستورهای نمونهٔ بازبینی‌شده را اجرا کنید.
هر درس در پوشهٔ جداگانه کار می‌کند. ساعت نمونه ثابت است اما نسخه و تنظیمات گیت می‌توانند خروجی را تغییر دهند.
"""

import os
import re
import shutil
import stat
import subprocess
import sys
from datetime import datetime, timedelta
from pathlib import Path

DEFAULT_USER = ("Sara Ahmadi", "sara@example.com")
REZA = ("Reza Karimi", "reza@example.com")
NEDA = ("Neda Moradi", "neda@example.com")
PYTHON = os.environ.get("JOZVEH_PYTHON", sys.executable)

_START = datetime(2026, 3, 21, 9, 0, 0)  # نوروز ۱۴۰۵، ساعت ۹ صبح
_state = {"repo": None, "clock": _START}


def playground():
    """مسیر پوشه‌ی زمین بازی"""
    return Path.cwd() / "playground" / _state.get("lesson", "example")


def _environment(user=None):
    # Do not inherit a parent's repo, identity, filters, hooks or signing preferences.
    env = {key: value for key, value in os.environ.items() if not key.startswith("GIT_")}
    env.update(
        GIT_CONFIG_GLOBAL=os.devnull,
        GIT_DEFAULT_HASH="sha1",
        GIT_DEFAULT_REF_FORMAT="files",
        GIT_CEILING_DIRECTORIES=str(playground().parent),
    )
    stamp = _state["clock"].strftime("%Y-%m-%dT%H:%M:%S+03:30")
    env.update(
        GIT_AUTHOR_DATE=stamp,
        GIT_COMMITTER_DATE=stamp,
        GIT_EDITOR="true",
        GIT_TERMINAL_PROMPT="0",
        GIT_PAGER="cat",
        LC_ALL="C.UTF-8",
        LANG="C.UTF-8",
        # پایان خط یکسان در همه‌ی سیستم‌عامل‌ها، حتی برای clone (نیازمند Git 2.31 یا جدیدتر)
        GIT_CONFIG_COUNT="1",
        GIT_CONFIG_KEY_0="core.autocrlf",
        GIT_CONFIG_VALUE_0="false",
        # پایتون‌هایی که اینجا اجرا می‌شوند کش بایت‌کد نسازند تا همیشه آخرین نسخه‌ی فایل‌ها اجرا شود
        PYTHONDONTWRITEBYTECODE="1",
    )
    if user:
        name, email = user
        env.update(
            GIT_AUTHOR_NAME=name,
            GIT_AUTHOR_EMAIL=email,
            GIT_COMMITTER_NAME=name,
            GIT_COMMITTER_EMAIL=email,
        )
    return env


def _clean(text):
    root = playground()
    variants = {str(root), root.as_posix()}
    if root.drive:
        variants.add("/" + root.drive[0].lower() + root.as_posix()[2:])
    for variant in sorted(variants, key=len, reverse=True):
        text = re.sub(re.escape(variant), "playground", text, flags=re.IGNORECASE)
    for python_path in {PYTHON, sys.executable}:
        text = text.replace(f'"{python_path}"', "python").replace(python_path, "python")
    return text


def _where(cwd):
    if cwd is not None:
        return Path(cwd)
    return _state["repo"] or playground()


def _execute(command, cwd, user, merge_streams=True):
    if not _where(cwd).resolve().is_relative_to(playground().resolve()):
        raise ValueError("پوشهٔ اجرا خارج از زمین بازی است")
    result = subprocess.run(
        command,
        shell=True,
        cwd=_where(cwd),
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT if merge_streams else subprocess.PIPE,
        text=True,
        encoding="utf-8",
        errors="replace",
        env=_environment(user),
    )
    _state["clock"] += timedelta(minutes=7)
    return result


def run(command, cwd=None, user=None, quiet=False):
    """دستور را مثل ترمینال اجرا و خروجی‌اش را چاپ می‌کند"""
    result = _execute(command, cwd, user)
    if not quiet:
        print(f"{_where(cwd).name} $ {_clean(command)}")
        output = _clean(result.stdout.rstrip())
        if output:
            print(output)
        print()


def capture(command, cwd=None, user=None):
    """دستور را بی‌صدا اجرا و خروجی‌اش را به‌شکل متن برمی‌گرداند"""
    return _clean(_execute(command, cwd, user, merge_streams=False).stdout.strip())


def _remove_readonly(function, path, *_):
    os.chmod(path, stat.S_IWRITE)
    function(path)


def reset_playground(lesson="example"):
    """فقط تمرین قبلی همین درس را پاک می‌کند، آن هم با نشانهٔ اختصاصی"""
    if not re.fullmatch(r"(?:[0-9]+[.][0-9]+|example)", lesson):
        raise ValueError("شمارهٔ درس معتبر نیست")
    _state["lesson"] = lesson
    root = playground()
    marker = root / ".jozveh-sandbox"
    label = f"jozveh-git:{lesson}:temporary"
    if root.parent.resolve() != Path.cwd().resolve() / "playground" or root.resolve() != root.parent.resolve() / lesson:
        raise RuntimeError("برای تمرین از پوشهٔ واقعی استفاده کنید، نه پیوند")
    if root.exists():
        if not marker.is_file() or marker.is_symlink() or marker.read_text(encoding="utf-8") != label:
            raise FileExistsError("پوشهٔ موجود متعلق به این تمرین نیست؛ ابتدا آن را جابه‌جا کنید")
        if sys.version_info >= (3, 12):
            shutil.rmtree(root, onexc=_remove_readonly)
        else:
            shutil.rmtree(root, onerror=_remove_readonly)
    root.mkdir(parents=True)
    marker.write_text(label, encoding="utf-8")
    _state["repo"] = None
    _state["clock"] = _START
    print(f"🧹 زمین بازی آماده است: playground/{lesson}")


def configure(path, user=DEFAULT_USER):
    """نام، ایمیل و پایان خط را فقط برای همین مخزن تمرینی تنظیم می‌کند"""
    name, email = user
    run(f'git config user.name "{name}"', cwd=path, quiet=True)
    run(f'git config user.email "{email}"', cwd=path, quiet=True)
    run("git config core.autocrlf false", cwd=path, quiet=True)


def new_repo(name, user=DEFAULT_USER, bare=False):
    """یک مخزن تازه در زمین بازی می‌سازد؛ دستورهای بعدی در همین مخزن اجرا می‌شوند"""
    path = (playground() / name).resolve()
    if not path.is_relative_to(playground().resolve()):
        raise ValueError("مسیر باید داخل زمین بازی باشد")
    path.mkdir(parents=True)
    run("git init --bare -b main" if bare else "git init -b main", cwd=path, quiet=True)
    if bare:
        print(f"☁️ مخزن سرور ساخته شد: playground/{playground().name}/{name}")
    else:
        configure(path, user)
        _state["repo"] = path
        print(f"📁 مخزن تازه ساخته شد: playground/{playground().name}/{name}")
    return path


def use(path):
    """از این به بعد دستورها را در این پوشه اجرا می‌کند"""
    if not Path(path).resolve().is_relative_to(playground().resolve()):
        raise ValueError("این مسیر خارج از زمین بازی است")
    _state["repo"] = Path(path)
    print(f"📂 حالا در پوشه‌ی {Path(path).name} هستیم")


def write(path, text):
    """یک فایل متنی در مخزن فعلی می‌نویسد؛ پایان خط در همه‌ی سیستم‌عامل‌ها یکسان است"""
    target = (_where(None) / path).resolve()
    if not target.is_relative_to(playground().resolve()):
        raise ValueError("مسیر باید داخل زمین بازی باشد")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8", newline="\n")


def append(path, text):
    """متنی را به انتهای یک فایل اضافه می‌کند"""
    target = (_where(None) / path).resolve()
    if not target.is_relative_to(playground().resolve()):
        raise ValueError("مسیر باید داخل زمین بازی باشد")
    with target.open("a", encoding="utf-8", newline="\n") as file:
        file.write(text)


def show(path):
    """محتوای یک فایل را با شماره‌ی خط نشان می‌دهد"""
    target = (_where(None) / path).resolve()
    if not target.is_relative_to(playground().resolve()):
        raise ValueError("مسیر باید داخل زمین بازی باشد")
    print(f"📄 {path}")
    for number, line in enumerate(target.read_text(encoding="utf-8").splitlines(), start=1):
        print(f"{number:>3} │ {line}")
    print()


def tree(path=None):
    """فایل‌ها و پوشه‌های یک مخزن را (بدون .git) نشان می‌دهد"""
    root = Path(path) if path else _where(None)
    print(f"🗂️ {root.name}/")
    items = sorted(item for item in root.rglob("*") if ".git" not in item.relative_to(root).parts)
    for item in items:
        depth = len(item.relative_to(root).parts) - 1
        icon = "📁" if item.is_dir() else "📄"
        print("    " * (depth + 1) + f"{icon} {item.name}")
    print()


def commit(message, user=None, quiet=True):
    """همه‌ی تغییرها را add و کامیت می‌کند"""
    run("git add -A", user=user, quiet=True)
    run(f'git commit -m "{message}"', user=user, quiet=quiet)


def history(steps, user=None):
    """یک تاریخچه‌ی آماده می‌سازد؛ هر قدم: (فایل، متن، پیام کامیت، کاربر اختیاری)"""
    for step in steps:
        path, text, message = step[:3]
        who = step[3] if len(step) > 3 else user
        write(path, text)
        commit(message, user=who)
    run("git log --oneline")
