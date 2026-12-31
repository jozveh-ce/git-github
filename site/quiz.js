// Interactive check for the end-of-lesson quizzes.
// Uses the same hashed answer keys as lessons/quiz.py, so answers never appear in the page.
(function () {
  "use strict";

  const PERSIAN_DIGITS = "۰۱۲۳۴۵۶۷۸۹";

  function toPersian(value) {
    return String(value).replace(/\d/g, (digit) => PERSIAN_DIGITS[Number(digit)]);
  }

  function toHex(buffer) {
    return Array.from(new Uint8Array(buffer))
      .map((byte) => byte.toString(16).padStart(2, "0"))
      .join("");
  }

  async function digest(lesson, number, answer) {
    const data = new TextEncoder().encode(`jozveh:${lesson}:${number}:${answer}`);
    const hash = await crypto.subtle.digest("SHA-256", data);
    return toHex(hash).slice(0, 16);
  }

  document.querySelectorAll(".quiz-box").forEach((box) => {
    const lesson = box.dataset.lesson;
    const keys = JSON.parse(box.dataset.keys);
    const button = box.querySelector("button");
    const score = box.querySelector(".quiz-score");

    if (!(window.crypto && crypto.subtle)) {
      score.textContent = "مرورگر شما بررسی خودکار را پشتیبانی نمی‌کند؛ پاسخ‌ها را در توضیح زیر ببینید";
      button.disabled = true;
      return;
    }

    button.addEventListener("click", async () => {
      let correct = 0;
      for (let number = 1; number <= keys.length; number += 1) {
        const row = box.querySelector(`.quiz-row[data-number="${number}"]`);
        const result = row.querySelector(".result");
        const chosen = row.querySelector("input:checked");
        if (!chosen) {
          result.textContent = "⬜ بی‌پاسخ";
          continue;
        }
        const isCorrect = (await digest(lesson, number, chosen.value)) === keys[number - 1];
        if (isCorrect) {
          correct += 1;
        }
        result.textContent = isCorrect ? "✅ درست" : "❌ دوباره فکر کنید";
      }
      score.textContent = `🏁 امتیاز شما: ${toPersian(correct)} از ${toPersian(keys.length)}`;
    });
  });
})();
