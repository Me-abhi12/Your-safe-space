// Affirmation
function showAffirmation() {
    const data = [
        "You are enough ❤️",
        "Stay strong 💪",
        "Better days are coming 🌈",
        "You matter ✨"
    ];
    document.getElementById("affirmationText").innerText =
        data[Math.floor(Math.random() * data.length)];
}

// Motivation
function showMotivation() {
    const data = [
        "Keep going 🚀",
        "Success is near 💯",
        "You can do it 🔥"
    ];
    document.getElementById("motivationText").innerText =
        data[Math.floor(Math.random() * data.length)];
}

// Breathing
function startBreathing() {
    let text = document.getElementById("breathText");

    text.innerText = "Inhale... 🫁";
    setTimeout(() => {
        text.innerText = "Hold... ⏳";
    }, 2000);
    setTimeout(() => {
        text.innerText = "Exhale... 🌿";
    }, 4000);
}