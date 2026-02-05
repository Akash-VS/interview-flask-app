const aiQuestion = document.getElementById("ai-question");
const userAnswer = document.getElementById("user-answer");

function startSpeaking() {
  const recognition = new webkitSpeechRecognition();
  recognition.lang = "en-US";
  recognition.start();

  recognition.onresult = (e) => {
    userAnswer.value = e.results[0][0].transcript;
  };
}

function sendAnswer() {
  const text = userAnswer.value.trim();
  if (!text) return;

  userAnswer.value = "";

  fetch("/hr_message", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text })
  })
  .then(res => res.json())
  .then(data => {
    aiQuestion.textContent = data.ai_text;
    speakAI(data.ai_text);

    if (data.end) {
      setTimeout(() => {
        window.location.href = "/hr_result";
      }, 3000);
    }
  });
}

function speakAI(text) {
  const speech = new SpeechSynthesisUtterance(text);
  speech.lang = "en-US";
  window.speechSynthesis.speak(speech);
}
