// ---------------- TIMER ----------------
let time = 8 * 60;
const timerEl = document.getElementById("timer");

const countdown = setInterval(() => {
  let min = Math.floor(time / 60);
  let sec = time % 60;

  timerEl.textContent = `${min}:${sec < 10 ? "0" : ""}${sec}`;

  if (time <= 0) {
    clearInterval(countdown);
    alert("GD Time Over! Generating feedback...");
    window.location.href = "/gd_feedback";
  }
  time--;
}, 1000);

// ---------------- CHAT ----------------
const chatBox = document.getElementById("chat-box");
const input = document.getElementById("userInput");

function addMessage(role, text) {
  const div = document.createElement("div");
  div.className = `msg ${role}`;
  div.innerHTML = `<strong>${role}:</strong> ${text}`;
  chatBox.appendChild(div);
  chatBox.scrollTop = chatBox.scrollHeight;
}

function sendMessage() {
  const text = input.value.trim();
  if (!text) return;

  // Show user message
  addMessage("You", text);
  input.value = "";

  // Send to backend
  fetch("/gd_message", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text })
  }).then(() => {
    // Fetch updated messages
    setTimeout(fetchMessages, 500);
  });
}

function fetchMessages() {
  fetch("/gd_fetch")
    .then(res => res.json())
    .then(data => {
      chatBox.innerHTML = "";
      data.messages.forEach(m => {
        addMessage(m.role, m.text);
      });
    });
}
