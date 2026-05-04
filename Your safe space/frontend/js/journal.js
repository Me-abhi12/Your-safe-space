function saveJournal() {

  const email = localStorage.getItem("userEmail");
  const text = document.getElementById("journalText").value;

  if (!email) {
    alert("Login first");
    return;
  }

  if (!text) {
    alert("Write something first");
    return;
  }

  fetch("http://127.0.0.1:5000/api/add-journal", {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({
      email: email,
      text: text
    })
  })
  .then(() => {
    alert("Saved");
    document.getElementById("journalText").value = "";
    loadJournal();
  });
}

function goBack() {
  window.location.href = "dashboard.html";
}
function loadJournal() {

  const email = localStorage.getItem("userEmail");

  fetch(`http://127.0.0.1:5000/api/get-journal/${email}`)
    .then(res => res.json())
    .then(data => {

      const list = document.getElementById("journalList");
      list.innerHTML = "";

      data.forEach(entry => {
        const li = document.createElement("li");
        li.textContent = entry.text;
        list.appendChild(li);
      });

    });
}


window.onload = loadJournal;