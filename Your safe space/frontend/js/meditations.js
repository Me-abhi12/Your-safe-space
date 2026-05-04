// Theme toggle
    function toggleTheme() {
      document.body.classList.toggle("dark-mode");
    }

    // Fetch user name from localStorage
    const userName = localStorage.getItem("username") || "Guest";
    const initial = userName.charAt(0).toUpperCase();

    document.getElementById("usernameDisplay").textContent = userName;
    document.getElementById("userInitial").textContent = initial;
    
    function stopMeditation() {
  const music = document.getElementById("bgMusic");

  music.pause();
  music.currentTime = 0;
}