"""
Builds the course website (GitHub Pages) from the lesson notebooks.

The notebooks stay the single source of truth. Every lesson becomes one HTML page whose
Markdown and code are rendered by GitHub's own Markdown API, so the pages look like the
repository while working without GitHub's notebook viewer, which is not reachable from
everywhere. The site also offers every notebook and a zip of all lessons for download,
and checks the end-of-lesson quizzes in the browser with the same hashed keys as quiz.py.

Usage:
    python tools/build_site.py --out _site

A GitHub token in GITHUB_TOKEN or GH_TOKEN raises the API rate limit; locally, the token
of the GitHub CLI (gh auth token) is used when it is available.
"""

from __future__ import annotations

import argparse
import html
import http.client
import json
import os
import re
import shutil
import subprocess
import time
import urllib.parse
import urllib.request
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LESSONS = ROOT / "lessons"
SITE_FILES = ROOT / "site"
REPO = "jozveh-ce/git-github"
REPO_URL = f"https://github.com/{REPO}"
SITE_URL = "https://jozveh-ce.github.io/git-github"
ROADMAP_URL = "https://github.com/jozveh-ce/roadmap"
ZIP_NAME = "git-github-lessons.zip"
CHEATSHEET = "cheatsheet/git-github-cheatsheet-fa.pdf"
MARK = "JOZVEHCELLMARK"

MODULES = {
    "01-git-basics": ("۱", "مبانی گیت", "#F05032", "🌱"),
    "02-github-basics": ("۲", "شروع کار با GitHub", "#2F81F7", "☁️"),
    "03-branching": ("۳", "شاخه‌ها", "#3FB950", "🌿"),
    "04-collaboration": ("۴", "همکاری", "#A371F7", "🤝"),
    "05-automation-and-release": ("۵", "خودکارسازی و انتشار", "#E3A008", "🤖"),
    "06-pro-git": ("۶", "گیت حرفه‌ای", "#DB61A2", "🧰"),
}
LEVELS = {"beginner": "🟢 مقدماتی", "intermediate": "🟡 متوسط", "advanced": "🔴 پیشرفته"}

QUIZ_INPUT_PREFIX = "# به‌جای None"
EXERCISE_PLACEHOLDER = "# پاسخ تمرین‌ها را اینجا بنویسید"
QUIZ_INSTRUCTION = "را در سلول زیر بنویسید و سلول بعدی را اجرا کنید"
QUIZ_INSTRUCTION_WEB = "را در کادر زیر انتخاب کنید و دکمه‌ی «بررسی پاسخ‌ها» را بزنید"
MARK_PATTERN = re.compile(rf"<p[^>]*>{MARK}-(\d+)-(md|code|out|quiz)</p>\s*")
FA_DIGITS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


def fa(value) -> str:
    return str(value).translate(FA_DIGITS)


def fa_id(lesson_id: str) -> str:
    return fa(lesson_id).replace(".", "٫")


# ----------------------------------------------------------------------------
# Inputs
# ----------------------------------------------------------------------------
def github_token() -> str | None:
    for name in ("GITHUB_TOKEN", "GH_TOKEN"):
        if os.environ.get(name):
            return os.environ[name]
    try:
        result = subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, timeout=20)
        return result.stdout.strip() or None
    except (OSError, subprocess.SubprocessError):
        return None


def render_markdown(text: str, token: str | None) -> str:
    """Renders Markdown exactly like a README on GitHub."""
    headers = {
        "Accept": "application/vnd.github+json",
        "Content-Type": "application/json",
        "User-Agent": "jozveh-site-builder",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    payload = json.dumps({"text": text, "mode": "markdown"}).encode("utf-8")
    for attempt in range(1, 6):
        request = urllib.request.Request("https://api.github.com/markdown", data=payload, headers=headers, method="POST")
        try:
            with urllib.request.urlopen(request, timeout=120) as response:
                return response.read().decode("utf-8")
        except (OSError, http.client.HTTPException) as error:
            if attempt == 5:
                raise
            print(f"  … Markdown API failed ({error}); retrying in {attempt * 5} s")
            time.sleep(attempt * 5)
    raise RuntimeError("unreachable")


def load_lessons() -> list[dict]:
    lessons = []
    for path in sorted(LESSONS.glob("*/*.ipynb")):
        notebook = json.loads(path.read_text(encoding="utf-8"))
        lessons.append({
            "path": path,
            "notebook": notebook,
            "meta": notebook["metadata"]["lesson"],
            "module": path.parent.name,
            "page": f"{path.parent.name}/{path.stem}.html",
        })
    return lessons


def load_answer_keys() -> dict:
    namespace: dict = {}
    exec((LESSONS / "quiz.py").read_text(encoding="utf-8"), namespace)
    return namespace["ANSWER_KEYS"]


# ----------------------------------------------------------------------------
# Lesson pages
# ----------------------------------------------------------------------------
def fence_for(text: str) -> str:
    longest = max((len(run) for run in re.findall(r"`+", text)), default=0)
    return "`" * max(3, longest + 1)


def lesson_markdown(lesson: dict) -> str:
    """One Markdown document per notebook, with a marker paragraph before every cell."""
    parts = []
    for index, cell in enumerate(lesson["notebook"]["cells"]):
        source = "".join(cell["source"])
        if cell["cell_type"] == "markdown":
            parts += [f"{MARK}-{index}-md", source.replace(QUIZ_INSTRUCTION, QUIZ_INSTRUCTION_WEB)]
            continue
        stripped = source.strip()
        if stripped.startswith(QUIZ_INPUT_PREFIX) or (stripped == EXERCISE_PLACEHOLDER and not cell.get("outputs")):
            continue
        if stripped.startswith("check_answers("):
            parts.append(f"{MARK}-{index}-quiz")
            continue
        fence = fence_for(source)
        parts += [f"{MARK}-{index}-code", f"{fence}python\n{source}\n{fence}"]
        output = "".join("".join(item.get("text", "")) for item in cell.get("outputs", []) if item.get("output_type") == "stream")
        if output.strip():
            fence = fence_for(output)
            parts += [f"{MARK}-{index}-out", f"{fence}text\n{output.rstrip()}\n{fence}"]
    return "\n\n".join(parts) + "\n"


def quiz_widget(lesson_id: str, keys: list[str]) -> str:
    rows = []
    for number in range(1, len(keys) + 1):
        options = "".join(
            f'<label><input type="radio" name="q{number}" value="{option}"> {fa(option)}</label>'
            for option in range(1, 5)
        )
        rows.append(f'<div class="quiz-row" data-number="{number}"><span class="q">پرسش {fa(number)}</span>{options}<span class="result"></span></div>')
    return (
        f'<div class="quiz-box" id="quiz" data-lesson="{lesson_id}" data-keys=\'{json.dumps(keys)}\'>'
        '<div class="quiz-head">✍️ گزینه‌ی درست هر پرسش را انتخاب کنید:</div>'
        + "".join(rows)
        + '<div class="quiz-actions"><button type="button">بررسی پاسخ‌ها</button><span class="quiz-score"></span></div>'
        '<noscript>برای بررسی خودکار، جاوااسکریپت مرورگر را روشن کنید.</noscript></div>'
    )


def lesson_body(lesson: dict, rendered: str, keys: list[str]) -> str:
    cells = lesson["notebook"]["cells"]
    pieces = MARK_PATTERN.split(rendered)
    blocks = []
    for position in range(1, len(pieces), 3):
        index, kind, chunk = int(pieces[position]), pieces[position + 1], pieces[position + 2]
        if kind == "md":
            blocks.append(f'<section class="cell cell-md">{chunk}</section>')
        elif kind == "code":
            number = cells[index].get("execution_count") or ""
            blocks.append(f'<div class="cell cell-code"><span class="cell-label">In [{number}]</span>{chunk}</div>')
        elif kind == "out":
            blocks.append(f'<div class="cell cell-out"><span class="cell-label">Out</span>{chunk}</div>')
        else:
            blocks.append(quiz_widget(lesson["meta"]["id"], keys))
    return "\n".join(blocks)


def rewrite_links(page_html: str, prefix: str) -> str:
    """Points links to lessons, the syllabus and the cheat sheet at the website instead of GitHub."""
    blob = re.escape(f"{REPO_URL}/blob/main/lessons/")
    page_html = re.sub(blob + r"([\w-]+)/([\w-]+)\.ipynb", lambda match: f"{prefix}{match.group(1)}/{match.group(2)}.html", page_html)
    page_html = page_html.replace(f'href="{REPO_URL}#readme"', f'href="{prefix}index.html"')
    page_html = page_html.replace(f'href="{REPO_URL}/tree/main/cheatsheet"', f'href="{prefix}index.html#cheatsheet"')
    return page_html


def title_html(title: str) -> str:
    escaped = html.escape(title)
    return re.sub(r"(?<![\w/])(\.[a-z][\w.-]*)", r"<code>\1</code>", escaped)


# ----------------------------------------------------------------------------
# Page template
# ----------------------------------------------------------------------------
FAVICON = "data:image/svg+xml," + urllib.parse.quote("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>🌱</text></svg>")


def page(title: str, description: str, body: str, prefix: str, path: str) -> str:
    canonical = f"{SITE_URL}/{path}"
    return f"""<!doctype html>
<html lang="fa" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(description)}">
<meta property="og:type" content="website">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(description)}">
<meta property="og:image" content="{SITE_URL}/assets/social-preview.png">
<meta property="og:url" content="{canonical}">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{canonical}">
<link rel="icon" href="{FAVICON}">
<link rel="stylesheet" href="{prefix}assets/github-markdown-light.css">
<link rel="stylesheet" href="{prefix}assets/site.css">
</head>
<body>
<header class="topbar">
  <a class="brand" href="{prefix}index.html">🌱 جزوه <small>· Git و GitHub</small></a>
  <nav>
    <a href="{prefix}index.html#lessons">📋 درس‌ها</a>
    <a class="optional" href="{prefix}index.html#cheatsheet">🗒️ برگه‌ی تقلب</a>
    <a class="optional" href="{prefix}downloads/{ZIP_NAME}">📥 دانلود درس‌ها</a>
    <a href="{REPO_URL}">GitHub ↗</a>
  </nav>
</header>
<main class="page markdown-body">
{body}
</main>
<footer class="site-footer">
  جزوه · آموزش مهندسی کامپیوتر به فارسی · متن‌ها <a href="https://creativecommons.org/licenses/by-sa/4.0/deed.fa">CC BY-SA 4.0</a> و کدها MIT<br>
  <a href="{REPO_URL}">مخزن این مسیر</a> · <a href="{ROADMAP_URL}">نقشه‌ی راه همه‌ی مسیرها</a> · <a href="{REPO_URL}/issues">گزارش اشکال</a>
</footer>
<script src="{prefix}assets/quiz.js" defer></script>
</body>
</html>
"""


# ----------------------------------------------------------------------------
# Home page
# ----------------------------------------------------------------------------
def home_body(lessons: list[dict], keys: dict, image_count: int) -> str:
    total_minutes = sum(lesson["meta"]["duration_minutes"] for lesson in lessons)
    question_count = sum(len(value) for value in keys.values())
    first = lessons[0]["page"]
    cards = []
    for module, (number, name, color, icon) in MODULES.items():
        items = []
        for lesson in (item for item in lessons if item["module"] == module):
            meta = lesson["meta"]
            items.append(
                f'<li><a href="{lesson["page"]}"><span class="id">{fa_id(meta["id"])}</span>'
                f'<span class="t">{title_html(meta["title_fa"])}</span>'
                f'<span class="meta" title="{LEVELS.get(meta["level"], "")}">{LEVELS.get(meta["level"], "").split()[0]} {fa(meta["duration_minutes"])} دقیقه</span></a></li>'
            )
        cards.append(f'<div class="module" style="--c:{color}"><h3>{icon} بخش {number} · {name}</h3><ol>{"".join(items)}</ol></div>')
    return f"""
<div class="hero"><img src="assets/track-banner.webp" alt="مسیر ۰۰: Git و GitHub به زبان ساده"></div>
<h1>مسیر ۰۰: Git و GitHub به زبان ساده</h1>
<p>یاد بگیرید تاریخچه‌ی کارتان را با <strong>Git</strong> نگه دارید، با <strong>GitHub</strong> در تیم همکاری کنید، کارتان را خودکار بیازمایید و منتشر کنید و در پروژه‌های متن‌باز مشارکت کنید. هر درس یک نوت‌بوک Jupyter است که می‌توانید همین‌جا بخوانید یا روی کامپیوتر خودتان اجرا کنید.</p>
<div class="stats"><span>📚 {fa(len(lessons))} درس</span><span>🧩 {fa(len(MODULES))} بخش</span><span>🖼️ {fa(image_count)} تصویر</span><span>✅ {fa(question_count)} پرسش</span><span>⏱️ حدود {fa(round(total_minutes / 60))} ساعت</span></div>
<div class="cta">
  <a class="primary" href="{first}">🚀 شروع از درس ۱٫۱</a>
  <a href="downloads/{ZIP_NAME}">📥 دانلود همه‌ی درس‌ها (zip)</a>
  <a href="{CHEATSHEET}">🗒️ برگه‌ی تقلب (PDF)</a>
</div>

<h2>🗺️ نقشه‌ی مسیر</h2>
<p><img src="06-pro-git/images/6-3-journey.webp" alt="نقشه‌ی ۱۵ درس مسیر Git و GitHub" width="100%"></p>

<h2 id="lessons">📋 درس‌ها</h2>
<div class="modules">{"".join(cards)}</div>

<h2 id="cheatsheet">🗒️ برگه‌ی تقلب</h2>
<p>همه‌ی دستورهای مهم مسیر در یک صفحه؛ <a href="{CHEATSHEET}">نسخه‌ی PDF برای چاپ (A3 افقی)</a> را دانلود کنید و کنار دستتان بگذارید.</p>
<p><a href="{CHEATSHEET}"><img src="06-pro-git/images/6-3-cheatsheet.webp" alt="برگه‌ی تقلب Git و GitHub" width="100%"></a></p>

<h2>⚙️ اجرای درس‌ها روی کامپیوتر خودتان</h2>
<ol>
  <li><a href="https://git-scm.com/downloads">Git</a> و <a href="https://www.python.org/downloads/">پایتون</a> (نسخه‌ی ۳٫۱۰ یا جدیدتر) را نصب کنید.</li>
  <li><a href="downloads/{ZIP_NAME}">فایل zip همه‌ی درس‌ها</a> را دانلود و باز کنید (یا مخزن را با <code>git clone</code> بگیرید).</li>
  <li>در پوشه‌ی <code>git-github</code> دستورهای زیر را بزنید و نوت‌بوک‌ها را به ترتیب اجرا کنید. VS Code با افزونه‌ی Jupyter هم کار می‌کند.</li>
</ol>
<pre><code>python -m venv .venv
# Windows:      .venv\\Scripts\\activate
# Linux/macOS:  source .venv/bin/activate
pip install -r requirements.txt
jupyter lab</code></pre>
<blockquote><p>💡 تمرین‌های گیت فقط داخل پوشه‌ی <code>playground</code> کنار هر نوت‌بوک اجرا می‌شوند و به فایل‌های دیگرتان دست نمی‌زنند. به لطف «ساعت ساختگی» زمین بازی، شناسه‌ی کامیت‌های شما دقیقاً با خروجی‌های درس یکی می‌شود.</p></blockquote>

<h2>🤝 مشارکت</h2>
<p>اشکال یا پیشنهاد؟ در <a href="{REPO_URL}/issues">Issues</a> یا <a href="{REPO_URL}/discussions">Discussions</a> بنویسید. پروژه‌ی پایانی مسیر را ساختید؟ لینکش را در Discussions بگذارید. 🎓</p>
<blockquote><p>🤖 درس‌ها با کمک هوش مصنوعی نوشته شده‌اند و همه‌ی کدهایشان خودکار اجرا و آزموده شده است؛ بازبینی انسانی محتوا در جریان است.</p></blockquote>
"""


# ----------------------------------------------------------------------------
# Build
# ----------------------------------------------------------------------------
def make_zip(target: Path) -> None:
    target.parent.mkdir(parents=True, exist_ok=True)
    skipped = {"playground", "__pycache__", ".ipynb_checkpoints"}
    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for name in ("README.md", "LICENSE", "LICENSE-CODE", "requirements.txt"):
            archive.write(ROOT / name, f"git-github/{name}")
        for folder in ("lessons", "cheatsheet"):
            for path in sorted((ROOT / folder).rglob("*")):
                if path.is_file() and not skipped.intersection(path.relative_to(ROOT).parts):
                    archive.write(path, f"git-github/{path.relative_to(ROOT).as_posix()}")


def build(out: Path) -> None:
    token = github_token()
    lessons = load_lessons()
    keys = load_answer_keys()
    if out.exists():
        shutil.rmtree(out)
    (out / "assets").mkdir(parents=True)

    for name in ("site.css", "github-markdown-light.css", "quiz.js"):
        shutil.copy(SITE_FILES / name, out / "assets" / name)
    shutil.copytree(SITE_FILES / "fonts", out / "assets" / "fonts")
    for name in ("track-banner.webp", "social-preview.png"):
        shutil.copy(ROOT / "assets" / name, out / "assets" / name)
    (out / "cheatsheet").mkdir()
    shutil.copy(ROOT / CHEATSHEET, out / CHEATSHEET)
    image_count = 0
    for module in MODULES:
        images = LESSONS / module / "images"
        shutil.copytree(images, out / module / "images")
        image_count += len(list(images.glob("*.webp")))

    for lesson in lessons:
        meta = lesson["meta"]
        rendered = render_markdown(lesson_markdown(lesson), token)
        body = rewrite_links(lesson_body(lesson, rendered, keys.get(meta["id"], [])), "../")
        file_name = lesson["path"].name
        toolbar = (
            '<div class="toolbar">'
            f'<a href="{file_name}" download>📓 نوت‌بوک این درس</a>'
            f'<a href="../downloads/{ZIP_NAME}">🗂️ همه‌ی درس‌ها برای اجرا (zip)</a>'
            f'<a href="{REPO_URL}/blob/main/lessons/{lesson["module"]}/{file_name}">↗️ این درس در GitHub</a>'
            "</div>"
        )
        title = f"درس {fa_id(meta['id'])}: {meta['title_fa']} · Git و GitHub · جزوه"
        description = f"درس {fa_id(meta['id'])} مسیر Git و GitHub به زبان فارسی: {meta['title_fa']}"
        target = out / lesson["page"]
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page(title, description, toolbar + body, "../", lesson["page"]), encoding="utf-8")
        shutil.copy(lesson["path"], target.parent / file_name)
        print(f"✓ {lesson['page']}")

    home = page(
        "مسیر Git و GitHub به زبان ساده · جزوه",
        "آموزش رایگان و فارسی Git و GitHub در ۱۵ درس با نوت‌بوک‌های Jupyter، تصویر، پرسش و تمرین؛ از اولین کامیت تا CI، انتشار و مشارکت در متن‌باز",
        home_body(lessons, keys, image_count),
        "",
        "",
    )
    (out / "index.html").write_text(home, encoding="utf-8")
    not_found = '<h1>صفحه پیدا نشد 🧭</h1><p>شاید نشانی عوض شده باشد. از <a href="/git-github/">صفحه‌ی اصلی مسیر</a> شروع کنید.</p>'
    (out / "404.html").write_text(page("صفحه پیدا نشد · جزوه", "صفحه پیدا نشد", not_found, "/git-github/", "404.html"), encoding="utf-8")

    urls = [f"{SITE_URL}/"] + [f"{SITE_URL}/{lesson['page']}" for lesson in lessons]
    sitemap = "".join(f"<url><loc>{url}</loc></url>" for url in urls)
    (out / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sitemap}</urlset>\n', encoding="utf-8")
    (out / ".nojekyll").write_text("", encoding="utf-8")
    make_zip(out / "downloads" / ZIP_NAME)
    print(f"✓ site built in {out} ({len(lessons)} lessons)")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build the course website from the lesson notebooks")
    parser.add_argument("--out", default="_site", help="output folder (default: _site)")
    arguments = parser.parse_args()
    build(Path(arguments.out).resolve())


if __name__ == "__main__":
    main()
