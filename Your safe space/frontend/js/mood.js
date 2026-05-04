// Username
const username = localStorage.getItem("username") || "User";
document.getElementById("username").textContent = username;

// Elements
const moodCards = document.querySelectorAll(".mood-card");
const moodList = document.getElementById("mood-list");
const moodNote = document.getElementById("moodNote");
const chartCanvas = document.getElementById("moodChart");

// Data
let moodLogs = JSON.parse(localStorage.getItem("moodLogs") || "[]");

// Add Mood
function addMoodLog(mood, note) {
  const timestamp = new Date().toLocaleString();

  const entry = {
    mood,
    note,
    timestamp
  };

  moodLogs.unshift(entry);

  // Save only last 30 entries
  localStorage.setItem("moodLogs", JSON.stringify(moodLogs.slice(0, 30)));

  displayMoodLogs();
  renderChart();
}

// Display Logs
function displayMoodLogs() {
  moodList.innerHTML = "";

  moodLogs.forEach(entry => {
    const li = document.createElement("li");

    li.textContent = `${entry.timestamp} - ${entry.mood} ${entry.note ? `– "${entry.note}"` : ""}`;

    moodList.appendChild(li);
  });
}

// Chart
let chartInstance;

function renderChart() {
  const last7 = moodLogs.slice(0, 7).reverse();

  const labels = last7.map(e => e.timestamp.split(",")[0]);
  const data = last7.map(e => moodToValue(e.mood));

  // Destroy old chart (IMPORTANT FIX)
  if (chartInstance) {
    chartInstance.destroy();
  }

  chartInstance = new Chart(chartCanvas, {
    type: "line",
    data: {
      labels: labels,
      datasets: [{
        label: "Mood Level",
        data: data,
        borderColor: "#3b82f6",
        backgroundColor: "rgba(59,130,246,0.2)",
        tension: 0.4,
        fill: true
      }]
    },
    options: {
      scales: {
        y: {
          min: 0,
          max: 4,
          ticks: {
            stepSize: 1,
            callback: value => valueToMood(value)
          }
        }
      }
    }
  });
}

// Mood Mapping
function moodToValue(mood) {
  return {
    Angry: 1,
    Sad: 2,
    Calm: 3,
    Happy: 4
  }[mood] || 0;
}

function valueToMood(val) {
  return ["", "Angry", "Sad", "Calm", "Happy"][val];
}

// Click Event
moodCards.forEach(card => {
  card.addEventListener("click", () => {
    const mood = card.dataset.mood;
    const note = moodNote.value.trim();

    addMoodLog(mood, note);

    moodNote.value = "";
  });
});

// Theme Toggle
function toggleTheme() {
  document.body.classList.toggle("dark-mode");
}

// 🔥 BACK BUTTON FUNCTION (THIS WAS MISSING)
function goBack() {
  window.location.href = "dashboard.html";
}

// Initialize
displayMoodLogs();
renderChart();
function clearMoodHistory() {
  const confirmClear = confirm("Are you sure you want to delete all mood history?");

  if (confirmClear) {
    localStorage.removeItem("moodLogs");
    moodLogs = [];
    displayMoodLogs();
    renderChart();
  }
}
