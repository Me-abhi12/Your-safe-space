import { auth } from "./firebase.js";
import { createUserWithEmailAndPassword } from "https://www.gstatic.com/firebasejs/10.12.2/firebase-auth.js";
function signupUser() {

  const email = document.getElementById("email").value;
  const password = document.getElementById("password").value;

  firebase.auth().createUserWithEmailAndPassword(email, password)
    .then(() => {
      alert("Account created 🎉");
      window.location.href = "dashboard.html";
    })
    .catch(error => {
      alert(error.message);
    });
}

function goToLogin() {
  window.location.href = "login.html";
}
window.signUp = function () {
  const email = document.getElementById("email").value;
  const password = document.getElementById("password").value;

  createUserWithEmailAndPassword(auth, email, password)
    .then((userCredential) => {
      alert("Signup successful 🎉");
      console.log(userCredential.user);
    })
    .catch((error) => {
      alert(error.message);
    });
};