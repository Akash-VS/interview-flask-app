const aiQuestion = document.getElementById("ai-question");
const userAnswer = document.getElementById("user-answer");
const qIndex = document.getElementById("q-index");

/* ---------------------------
   SPEECH TO TEXT
---------------------------- */
function startSpeaking() {
  const recognition = new webkitSpeechRecognition();
  recognition.lang = "en-US";
  recognition.start();

  recognition.onresult = function (event) {
    userAnswer.value = event.results[0][0].transcript;
  };
}

/* ---------------------------
   SUBMIT ANSWER
---------------------------- */
function submitAnswer() {
  const text = userAnswer.value.trim();
  if (!text) return;

  userAnswer.value = "";

  fetch("/tech_message", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text })
  })
    .then(res => res.json())
    .then(data => {
      aiQuestion.textContent = data.ai_text;
      speakAI(data.ai_text);

      if (!data.end) {
        qIndex.textContent = data.q_no;
      }

      if (data.end) {
        setTimeout(() => {
          window.location.href = "/round4_result";
        }, 3000);
      }
    });
}

/* ---------------------------
   AI VOICE
---------------------------- */
function speakAI(text) {
  const speech = new SpeechSynthesisUtterance(text);
  speech.lang = "en-US";
  speech.rate = 0.95;
  window.speechSynthesis.speak(speech);
}
