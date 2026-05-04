function loginUser() {

  const email = document.getElementById("email").value;
  const password = document.getElementById("password").value;

  function goToSignup() {
  window.location.href = "signup.html";
}

  firebase.auth().signInWithEmailAndPassword(email, password)
    .then((userCredential) => {

      const user = userCredential.user;

      localStorage.setItem("userEmail", user.email);

      fetch("http://127.0.0.1:5000/api/save-user", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({
          uid: user.uid,
          email: user.email
        })
      });

      alert("Login successful");

      window.location.href = "dashboard.html";

    })
    .catch((error) => {
      alert(error.message);
    });
}
