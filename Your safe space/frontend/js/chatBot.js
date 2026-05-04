function sendMessage() {

  const input = document.getElementById("userInput");
  const chatBox = document.getElementById("chatBox");

  const userText = input.value.trim();

  if (!userText) return;

  chatBox.innerHTML += `<p><b>You:</b> ${userText}</p>`;

  let reply = "I'm here for you 💙";

  const text = userText.toLowerCase();

  if (text.includes("sad") || text.includes("cry")) {
    reply = "I'm really sorry you're feeling this way. You're not alone.";
  }
  else if (text.includes("happy")) {
    reply = "That’s beautiful ✨ Hold on to that feeling!";
  }
  else if (text.includes("stress") || text.includes("anxious")) {
    reply = "Take a slow breath in… and out. You’re doing your best.";
  }
  else if (text.includes("lonely")) {
    reply = "Even in loneliness, you're not truly alone. I'm here with you.";
  }

  chatBox.innerHTML += `<p><b>Bot:</b> ${reply}</p>`;

  input.value = "";
  chatBox.scrollTop = chatBox.scrollHeight;
}

function goBack() {
  window.location.href = "../html/dashboard.html";
}
function sendMessage() {
  let input = document.getElementById("userInput").value.toLowerCase();
  let chatBox = document.getElementById("chatBox");

  if (input.trim() === "") return;

  // Show user message
  chatBox.innerHTML += `<p><b>You:</b> ${input}</p>`;

  let response = "";

  // Smarter responses
  if (input.includes("sad") || input.includes("depressed")) {
    response = "I'm really sorry you're feeling this way 💙 Do you want to talk about what's bothering you?";
  } 
  else if (input.includes("happy")) {
    response = "That’s wonderful 😊 What made you feel happy today?";
  } 
  else if (input.includes("anxious") || input.includes("stress")) {
    response = "It sounds overwhelming. Try taking a slow deep breath. I'm here with you 🤍";
  } 
  else if (input.includes("alone")) {
    response = "You’re not alone right now. I’m here listening to you 💫";
  } 
  else if (input.includes("angry")) {
    response = "It's okay to feel angry. Want to share what happened?";
  } 
  else if (input.includes("tired")) {
    response = "Sounds like you need some rest 😌 Have you been taking care of yourself?";
  } 
  else {
    // Random fallback replies
    const replies = [
      "Tell me more about that 🤔",
      "I'm listening 💙",
      "That sounds important. Go on...",
      "How does that make you feel?",
      "You can share anything here 🌸"
    ];
    response = replies[Math.floor(Math.random() * replies.length)];
  }

  // Show bot reply
  setTimeout(() => {
    chatBox.innerHTML += `<p><b>Bot:</b> ${response}</p>`;
    chatBox.scrollTop = chatBox.scrollHeight;
  }, 500);

  document.getElementById("userInput").value = "";
}