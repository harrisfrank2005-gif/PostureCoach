// Experiment 2: Form validation using JavaScript
// Each rule returns an error message (string) or "" when the value is valid.

const form = document.getElementById("checkinForm");

const rules = {
  fullname(v) {
    if (!v.trim()) return "Name is required.";
    if (!/^[A-Za-z ]{3,}$/.test(v.trim())) return "Use letters and spaces only (min 3 characters).";
    return "";
  },
  email(v) {
    if (!v.trim()) return "Email is required.";
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) return "Enter a valid email address.";
    return "";
  },
  phone(v) {
    if (!v) return "Mobile number is required.";
    if (!/^[6-9]\d{9}$/.test(v)) return "Enter a valid 10-digit number starting with 6-9.";
    return "";
  },
  age(v) {
    if (v === "") return "Age is required.";
    const n = Number(v);
    if (!Number.isInteger(n) || n < 12 || n > 90) return "Age must be a whole number between 12 and 90.";
    return "";
  },
  exercise(v) { return v ? "" : "Please select an exercise."; },
  rating(v) {
    if (v === "") return "Rating is required.";
    const n = Number(v);
    if (!Number.isInteger(n) || n < 1 || n > 10) return "Rating must be a whole number from 1 to 10.";
    return "";
  },
  password(v) {
    if (!v) return "Password is required.";
    if (v.length < 8) return "Password must be at least 8 characters.";
    if (!/[A-Za-z]/.test(v) || !/\d/.test(v)) return "Password needs at least one letter and one number.";
    return "";
  },
  confirm(v) {
    if (!v) return "Please confirm your password.";
    if (v !== document.getElementById("password").value) return "Passwords do not match.";
    return "";
  },
  notes(v) { return v.length > 200 ? "Notes must be 200 characters or fewer." : ""; },
  terms() { return document.getElementById("terms").checked ? "" : "You must accept the terms."; }
};

function showMessage(input, message) {
  const error = input.parentElement.querySelector(".error");
  if (error) error.textContent = message;
  input.classList.toggle("invalid", message !== "");
  input.classList.toggle("valid", message === "" && input.type !== "checkbox");
}

function validateField(input) {
  const rule = rules[input.id];
  if (!rule) return true;
  const message = rule(input.value);
  showMessage(input, message);
  return message === "";
}

const fields = Array.from(form.querySelectorAll("input, select, textarea"));

// Live validation: check when the user leaves a field, and keep re-checking after the first error
fields.forEach((input) => {
  input.addEventListener("blur", () => validateField(input));
  input.addEventListener("input", () => {
    if (input.classList.contains("invalid")) validateField(input);
  });
  input.addEventListener("change", () => validateField(input));
});

// Password strength meter
document.getElementById("password").addEventListener("input", (e) => {
  const v = e.target.value;
  let score = 0;
  if (v.length >= 8) score++;
  if (/[A-Z]/.test(v) && /[a-z]/.test(v)) score++;
  if (/\d/.test(v)) score++;
  if (/[^A-Za-z0-9]/.test(v)) score++;
  const bar = document.getElementById("strengthBar");
  bar.style.width = score * 25 + "%";
  bar.style.background = ["#ff5a5a", "#ff5a5a", "#ff7a1a", "#e8c200", "#00c2a8"][score];
});

// Character counter for notes
document.getElementById("notes").addEventListener("input", (e) => {
  document.getElementById("counter").textContent = e.target.value.length + " / 200";
});

// Submit: validate everything, block submission if anything is wrong
form.addEventListener("submit", (event) => {
  event.preventDefault();
  let allValid = true;
  fields.forEach((input) => { if (!validateField(input)) allValid = false; });
  const success = document.getElementById("success");
  if (allValid) {
    success.style.display = "block";
    window.scrollTo({ top: 0, behavior: "smooth" });
    form.reset();
    fields.forEach((f) => f.classList.remove("valid"));
    document.getElementById("strengthBar").style.width = "0";
    document.getElementById("counter").textContent = "0 / 200";
  } else {
    success.style.display = "none";
    const firstBad = form.querySelector(".invalid");
    if (firstBad) firstBad.focus();
  }
});

form.addEventListener("reset", () => {
  form.querySelectorAll(".error").forEach((e) => (e.textContent = ""));
  fields.forEach((f) => f.classList.remove("invalid", "valid"));
  document.getElementById("success").style.display = "none";
});
