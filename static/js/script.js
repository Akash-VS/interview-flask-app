document.addEventListener("DOMContentLoaded", () => {

  /* ===============================
     HEAVY SNOW (ALL PAGES SAFE)
  ============================== */

  const canvas = document.getElementById("snow");
  if (canvas) {
    const ctx = canvas.getContext("2d");

    function resize() {
      canvas.width = window.innerWidth;
      canvas.height = window.innerHeight;
    }
    resize();
    window.addEventListener("resize", resize);

    const FLAKE_COUNT = window.innerWidth < 768 ? 180 : 320;
    let flakes = [];

    for (let i = 0; i < FLAKE_COUNT; i++) {
      flakes.push({
        x: Math.random() * canvas.width,
        y: Math.random() * canvas.height,
        r: Math.random() * 3 + 1,
        s: Math.random() * 1.4 + 0.4
      });
    }

    function snow() {
      ctx.clearRect(0, 0, canvas.width, canvas.height);
      ctx.fillStyle = "rgba(200,220,255,0.9)";
      ctx.beginPath();

      flakes.forEach(f => {
        ctx.moveTo(f.x, f.y);
        ctx.arc(f.x, f.y, f.r, 0, Math.PI * 2);
      });

      ctx.fill();

      flakes.forEach(f => {
        f.y += f.s;
        if (f.y > canvas.height) {
          f.y = -5;
          f.x = Math.random() * canvas.width;
        }
      });

      requestAnimationFrame(snow);
    }
    snow();
  }

  /* ===============================
     SCROLL REVEAL
  ============================== */

  const reveals = document.querySelectorAll(".reveal");
  function revealOnScroll() {
    const trigger = window.innerHeight * 0.85;
    reveals.forEach(el => {
      if (el.getBoundingClientRect().top < trigger) {
        el.classList.add("active");
      }
    });
  }
  window.addEventListener("scroll", revealOnScroll);
  revealOnScroll();

  /* ===============================
     CURSOR FOLLOWING SPHERE
  ============================== */

  const cursorGlow = document.getElementById("cursor-glow");
  if (cursorGlow) {
    document.addEventListener("mousemove", (e) => {
      cursorGlow.style.transform =
        `translate3d(${e.clientX}px, ${e.clientY}px, 0) translate(-50%, -50%)`;
    });
  }

  /* ===============================
     REGISTER PAGE INTERACTIONS
  ============================== */

  const passwordInput = document.getElementById("password");
  const hint = document.getElementById("passwordHint");

  if (passwordInput && hint) {
    passwordInput.addEventListener("input", () => {
      const value = passwordInput.value;

      if (value.length === 0) {
        hint.textContent = "Use at least 6 characters";
        hint.className = "password-hint";
      } else if (value.length < 6) {
        hint.textContent = "Password too short";
        hint.className = "password-hint weak";
      } else {
        hint.textContent = "Looks good 👍";
        hint.className = "password-hint strong";
      }
    });
  }

  const registerForm = document.getElementById("registerForm");
  if (registerForm) {
    registerForm.addEventListener("submit", () => {
      const btn = registerForm.querySelector("button");
      btn.innerText = "Creating account...";
    });
  }

});
