function goToMood() {
  window.location.href = "mood.html";
}

function goToJournal() {
  window.location.href = "journal.html";
}

function goToChatbot() {
  window.location.href = "chatbot.html";
}

function logoutUser() {
  localStorage.removeItem("userEmail");
  window.location.href = "login.html";
}
document.querySelectorAll(".flip-card").forEach(card => {
  card.addEventListener("click", () => {
    card.querySelector(".flip-inner").classList.toggle("flipped");
  });
});