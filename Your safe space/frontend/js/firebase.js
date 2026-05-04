// Import Firebase
import { initializeApp } from "https://www.gstatic.com/firebasejs/10.12.2/firebase-app.js";
import { getAuth } from "https://www.gstatic.com/firebasejs/10.12.2/firebase-auth.js";

// Your Firebase config (PASTE YOUR VALUES HERE)
const firebaseConfig = {
  apiKey: "AIzaSyDWWQNglatsZHzH8RJP6guYdZWd_Ymv6SA",
  authDomain: "your-safe-space-1092d.firebaseapp.com",
  projectId: "your-safe-space-1092d",
  storageBucket: "your-safe-space-1092d.firebasestorage.app",
  messagingSenderId: "353703284571",
  appId: "1:353703284571:web:e107017acea188804a947e",
  measurementId: "G-JZFG1W06FJ"
};

// Initialize Firebase
const app = initializeApp(firebaseConfig);

// Export auth
export const auth = getAuth(app);