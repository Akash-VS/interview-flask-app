let time = 10 * 60; // 10 minutes in seconds

const timerEl = document.getElementById("timer");
const form = document.getElementById("quizForm");

if (timerEl && form) {
  const countdown = setInterval(() => {
    const minutes = Math.floor(time / 60);
    const seconds = time % 60;

    timerEl.textContent =
      `${minutes}:${seconds < 10 ? "0" : ""}${seconds}`;

    if (time <= 0) {
      clearInterval(countdown);
      alert("⏱ Time is up! Submitting your test...");
      form.submit();
      return;
    }

    time--;
  }, 1000);

  /* Anti-tab-switch (soft warning) */
  document.addEventListener("visibilitychange", () => {
    if (document.hidden) {
      alert("⚠ Do not switch tabs during the exam!");
    }
  });
}
