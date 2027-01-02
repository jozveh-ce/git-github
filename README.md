<p align="center"><img src="assets/track-banner.webp" width="100%" alt="Git و GitHub از اولین Commit تا Release"></p>

<div dir="rtl">

# Git و GitHub از اولین Commit تا Release

**[اولین درس](https://jozveh-ce.github.io/git-github/01-git-basics/01-what-is-git.html)** · [سایت و جست‌وجو](https://jozveh-ce.github.io/git-github/) · [بستهٔ Notebook و پروژه‌ها](https://jozveh-ce.github.io/git-github/downloads/git-github-lessons.zip) · [مطالعهٔ آفلاین](https://jozveh-ce.github.io/git-github/downloads/git-github-offline.zip) · [برگهٔ مرور PDF](cheatsheet/git-github-cheatsheet-fa.pdf)

**[کارگاه‌های ۶ فصل](https://jozveh-ce.github.io/git-github/#workshops)** · [پروژهٔ تکمیلی: بازبینی تغییر قیمت پیش از Merge](https://jozveh-ce.github.io/git-github/06-pro-git/03-pro-toolbox.html#project-lab)

در پایان هر فصل، یک مسئله را در سه مرحله حل کنید. جواب عددی را در مرورگر بسنجید، روش را بنویسید و حالت مرزی را با پاسخ تشریحی مقایسه کنید. در Notebook، پروژه و Testها را با بستهٔ کامل اجرا کنید.

بدون حساب GitHub هم می‌توانید از اولین Repository شروع کنید، با `git add -p` تغییرها را جدا کنید، Conflict را حل کنید، Interactive Rebase را در یک Branch خصوصی امتحان کنید و در پروژهٔ نهایی از Issue به Release برسید.

**۱۵ درس · ۶ آزمون فصل · ۱۰۰ سؤال · ۶۰ تمرین** · مسیر ۰۰ از [جزوه · مهندسی کامپیوتر به فارسی](https://github.com/jozveh-ce) · [همهٔ مسیرها](https://github.com/jozveh-ce/roadmap)

**[راهنمای خودآموز و رفع اشکال](https://jozveh-ce.github.io/git-github/#practice)** · در مجموع ۳۰ مثال حل‌شده در بخش اختصاصی درس‌ها؛ برای هر درس دو سؤال با کد اجرایی، خروجی و تحلیل. قبل از باز کردن پاسخ، نتیجهٔ خودتان را بنویسید. [راهنمای متنی](STUDY.md)

## از کدام نسخه استفاده کنم؟

- **بدون نصب:** [سایت دوره](https://jozveh-ce.github.io/git-github/)، با تم تیره، جست‌وجو، ادامه از آخرین درس، تصویر قابل بزرگ‌نمایی و تصحیح مستقل Quiz درس و آزمون فصل. برای خواندن آفلاین بستهٔ مرورگر را کامل استخراج کنید و `index.html` را باز کنید.
- **برای اجرا:** [بستهٔ کامل](https://jozveh-ce.github.io/git-github/downloads/git-github-lessons.zip) را بگیرید، همهٔ پوشه‌ها را با هم نگه دارید و [راهنمای نصب و مطالعه](STUDY.md) را بخوانید. دانلود یک Notebook به‌تنهایی برای تصویرها و ماژول مشترک کافی نیست.
- **در هر درس:** خروجی را پیش‌بینی کنید، مثال را تغییر دهید، Quiz را پاسخ دهید و سه تمرین با راه‌حل تاشو را حل کنید. در تمرین چهارم، بدنهٔ `solve` را در Jupyter کامل کنید. نتیجه همان‌جا با چند Test کنترل می‌شود. Testهای آموزشی جای Code Review را نمی‌گیرند.
- **پایان هر فصل:** در آخرین درس فصل چهار سناریوی تازه برای پیش‌بینی خروجی، Debugging و تصمیم عملی وجود دارد. امتیاز این بخش مستقل است. هدف پیشنهادی، سه پاسخ درست از چهار و اجرای موفق تمرین کدنویسی است.

اصطلاحات فنی به زبان اصلی آمده‌اند؛ نقش هر اصطلاح در مثال به فارسی توضیح داده می‌شود. برای تغییر تم در JupyterLab، از Settings → Theme استفاده کنید. رنگ GitHub از تنظیمات حساب و مرورگر می‌آید.

## پروژهٔ نهایی و محیط اجرا

[پروژهٔ تیمی کافه](projects/team-release/) سه Test اولیه، قالب Issue و PR، Workflow و Rubric ده‌امتیازی دارد. در Repository خودتان تمرین کنید؛ هیچ ارسالی به یک پروژهٔ دیگر لازم نیست. نقش یک Review مستقل را با Self-review اشتباه نگیرید.

نمونه‌ها با Git واقعی و دادهٔ فرضی در Folder تمرین اجرا می‌شوند؛ برای آماده‌سازی دوبارهٔ هر درس، داده‌های موقت همان تمرین از نو ساخته می‌شوند. تغییر ارزشمند را بیرون از آن نگه دارید. این تمرین‌ها محیط امنیتی اجرای کد ناشناس نیستند. [مسیر بعدی: Python](https://jozveh-ce.github.io/python/).

<p align="center"><img src="lessons/06-pro-git/images/6-3-journey.webp" alt="نقشهٔ ۱۵ درس Git و GitHub" width="100%"></p>

### فصل ۱ · Git Basics

|درس|مطالعه|زمان پایه|اجرای محلی|
|---|---|---|---|
|۱٫۱|[Git چیست؟ اولین Repository و Commit](https://jozveh-ce.github.io/git-github/01-git-basics/01-what-is-git.html)|۴۵ دقیقه|[Notebook](lessons/01-git-basics/01-what-is-git.ipynb)|
|۱٫۲|[خواندن History با log، diff، show و blame](https://jozveh-ce.github.io/git-github/01-git-basics/02-history-and-diff.html)|۵۰ دقیقه|[Notebook](lessons/01-git-basics/02-history-and-diff.ipynb)|
|۱٫۳|[برگشت از اشتباه و کار با .gitignore](https://jozveh-ce.github.io/git-github/01-git-basics/03-undo-and-gitignore.html)|۵۵ دقیقه|[Notebook](lessons/01-git-basics/03-undo-and-gitignore.ipynb)|

**[آزمون فصل ۱ · ۴ سناریو](https://jozveh-ce.github.io/git-github/01-git-basics/03-undo-and-gitignore.html#chapter-exam)**

### فصل ۲ · شروع با GitHub

|درس|مطالعه|زمان پایه|اجرای محلی|
|---|---|---|---|
|۲٫۱|[حساب GitHub، امنیت و Profile](https://jozveh-ce.github.io/git-github/02-github-basics/01-account-and-security.html)|۵۰ دقیقه|[Notebook](lessons/02-github-basics/01-account-and-security.ipynb)|
|۲٫۲|[کار با Remote؛ clone، push، fetch و pull](https://jozveh-ce.github.io/git-github/02-github-basics/02-remotes-push-pull.html)|۵۵ دقیقه|[Notebook](lessons/02-github-basics/02-remotes-push-pull.ipynb)|
|۲٫۳|[Markdown و نوشتن README حرفه‌ای](https://jozveh-ce.github.io/git-github/02-github-basics/03-markdown-and-readme.html)|۵۰ دقیقه|[Notebook](lessons/02-github-basics/03-markdown-and-readme.ipynb)|

**[آزمون فصل ۲ · ۴ سناریو](https://jozveh-ce.github.io/git-github/02-github-basics/03-markdown-and-readme.html#chapter-exam)**

### فصل ۳ · Branch، Merge و Rebase

|درس|مطالعه|زمان پایه|اجرای محلی|
|---|---|---|---|
|۳٫۱|[Branch و Merge](https://jozveh-ce.github.io/git-github/03-branching/01-branches-and-merge.html)|۵۵ دقیقه|[Notebook](lessons/03-branching/01-branches-and-merge.ipynb)|
|۳٫۲|[رفع Merge Conflict و کار با Rebase](https://jozveh-ce.github.io/git-github/03-branching/02-conflicts-and-rebase.html)|۶۰ دقیقه|[Notebook](lessons/03-branching/02-conflicts-and-rebase.ipynb)|

**[آزمون فصل ۳ · ۴ سناریو](https://jozveh-ce.github.io/git-github/03-branching/02-conflicts-and-rebase.html#chapter-exam)**

### فصل ۴ · کار تیمی با GitHub

|درس|مطالعه|زمان پایه|اجرای محلی|
|---|---|---|---|
|۴٫۱|[Fork و Pull Request](https://jozveh-ce.github.io/git-github/04-collaboration/01-fork-and-pull-request.html)|۶۰ دقیقه|[Notebook](lessons/04-collaboration/01-fork-and-pull-request.ipynb)|
|۴٫۲|[Issue، Code Review و GitHub Projects](https://jozveh-ce.github.io/git-github/04-collaboration/02-issues-review-projects.html)|۵۰ دقیقه|[Notebook](lessons/04-collaboration/02-issues-review-projects.ipynb)|

**[آزمون فصل ۴ · ۴ سناریو](https://jozveh-ce.github.io/git-github/04-collaboration/02-issues-review-projects.html#chapter-exam)**

### فصل ۵ · GitHub Actions و Release

|درس|مطالعه|زمان پایه|اجرای محلی|
|---|---|---|---|
|۵٫۱|[GitHub Actions و CI](https://jozveh-ce.github.io/git-github/05-automation-and-release/01-github-actions-ci.html)|۶۰ دقیقه|[Notebook](lessons/05-automation-and-release/01-github-actions-ci.ipynb)|
|۵٫۲|[Tag، Release و GitHub Pages](https://jozveh-ce.github.io/git-github/05-automation-and-release/02-tags-releases-pages.html)|۵۵ دقیقه|[Notebook](lessons/05-automation-and-release/02-tags-releases-pages.ipynb)|

**[آزمون فصل ۵ · ۴ سناریو](https://jozveh-ce.github.io/git-github/05-automation-and-release/02-tags-releases-pages.html#chapter-exam)**

### فصل ۶ · Git پیشرفته

|درس|مطالعه|زمان پایه|اجرای محلی|
|---|---|---|---|
|۶٫۱|[Open Source، License و اولین مشارکت](https://jozveh-ce.github.io/git-github/06-pro-git/01-open-source-and-licenses.html)|۵۰ دقیقه|[Notebook](lessons/06-pro-git/01-open-source-and-licenses.ipynb)|
|۶٫۲|[درون Git؛ Object، Hash و ساخت Commit](https://jozveh-ce.github.io/git-github/06-pro-git/02-git-internals.html)|۶۰ دقیقه|[Notebook](lessons/06-pro-git/02-git-internals.ipynb)|
|۶٫۳|[ابزارهای پیشرفتهٔ Git و پروژهٔ تیمی](https://jozveh-ce.github.io/git-github/06-pro-git/03-pro-toolbox.html)|۷۵ دقیقه|[Notebook](lessons/06-pro-git/03-pro-toolbox.ipynb)|

**[آزمون فصل ۶ · ۴ سناریو](https://jozveh-ce.github.io/git-github/06-pro-git/03-pro-toolbox.html#chapter-exam)**

## منابع، کنترل کیفیت و مشارکت

[راهنمای منابع و اعتباردهی](SOURCES.md) · [راهنمای مطالعه و تمرین](STUDY.md) · [برگهٔ چاپی](cheatsheet/git-github-cheatsheet-fa.pdf) · [وضعیت CI](https://github.com/jozveh-ce/git-github/actions/workflows/verify.yml)

<p align="center"><img src="lessons/06-pro-git/images/6-3-cheatsheet.webp" alt="برگهٔ مرور Git و GitHub" width="100%"></p>

یک Workflow نسخهٔ مرورگر را از خروجی ذخیره‌شده می‌سازد؛ Workflow جدا روی شاخهٔ اصلیِ بازبینی‌شده، Notebookها و پاسخ‌های نمونه را در Kernel مستقل آزمایش می‌کند. فقط کدی را اجرا کنید که قبلاً بررسی کرده‌اید. [راهنمای نگهداری](tools/README.md) · [گزارش اشکال](https://github.com/jozveh-ce/git-github/issues) · [گفت‌وگو](https://github.com/jozveh-ce/git-github/discussions)

متن و تصویر تألیفی تحت [CC BY-SA 4.0](LICENSE) و کد آموزشی تحت [MIT](LICENSE-CODE) منتشر می‌شوند. داده‌ها، ابزارها و فونت‌ها مجوز مستقل خود را دارند. محتوای اولیه با کمک AI تهیه شده است. اجرای خودکار، بازبینی مستقل انسانی را جایگزین نمی‌کند.

</div>
