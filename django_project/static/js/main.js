/* PostureCoach front-end: nav toggle, daily tip, stretch timer, client-side form validation (Exp 2) */
document.addEventListener("DOMContentLoaded", function () {
  // ----- Mobile nav -----
  var toggle = document.getElementById("nav-toggle");
  if (toggle) {
    toggle.addEventListener("click", function () {
      document.getElementById("nav-links").classList.toggle("open");
    });
  }

  // ----- Daily posture tip (changes every day) -----
  var tipBox = document.getElementById("daily-tip");
  if (tipBox) {
    var tips = [
      "Keep your ears stacked over your shoulders, not out in front of them.",
      "Every 30 minutes, stand up and roll your shoulders back 10 times.",
      "Raise your screen so the top is at eye level.",
      "When you squat, push your knees out in line with your toes.",
      "Squeeze your glutes in a plank to stop your hips from sagging.",
      "Hinge at the hips when lifting, never round your lower back.",
      "Breathe into your belly, not your shoulders.",
      "Keep both feet flat on the floor when sitting.",
      "Try the wall test: heels, hips, shoulders and head touching the wall.",
      "Look at a mirror or record a short video to check your form."
    ];
    var dayOfYear = Math.floor((new Date() - new Date(new Date().getFullYear(), 0, 0)) / 86400000);
    tipBox.textContent = tips[dayOfYear % tips.length];
  }

  // ----- Stretch break timer -----
  var display = document.getElementById("timer-display");
  if (display) {
    var START = 5 * 60, remaining = START, interval = null;
    var pad = function (n) { return String(n).padStart(2, "0"); };
    var render = function () { display.textContent = pad(Math.floor(remaining / 60)) + ":" + pad(remaining % 60); };
    var startBtn = document.getElementById("timer-start");
    startBtn.addEventListener("click", function () {
      if (interval) { clearInterval(interval); interval = null; startBtn.textContent = "Resume"; return; }
      startBtn.textContent = "Pause";
      interval = setInterval(function () {
        remaining--; render();
        if (remaining <= 0) {
          clearInterval(interval); interval = null; startBtn.textContent = "Start";
          display.textContent = "Break done!"; remaining = START;
        }
      }, 1000);
    });
    document.getElementById("timer-reset").addEventListener("click", function () {
      clearInterval(interval); interval = null; remaining = START; startBtn.textContent = "Start"; render();
    });
  }

  // ----- Form validation helpers -----
  function setError(input, message) {
    clearError(input);
    input.classList.add("invalid");
    var small = document.createElement("small");
    small.className = "error js-error";
    small.textContent = message;
    input.insertAdjacentElement("afterend", small);
  }
  function clearError(input) {
    input.classList.remove("invalid");
    var next = input.nextElementSibling;
    if (next && next.classList.contains("js-error")) next.remove();
  }
  function field(form, id) { return form.querySelector("#" + id); }

  var rules = {
    checkin: function (form) {
      var ok = true;
      var rating = field(form, "id_posture_rating");
      var n = Number(rating.value);
      if (!rating.value || !Number.isInteger(n) || n < 1 || n > 10) { setError(rating, "Rating must be a whole number from 1 to 10."); ok = false; }
      var issue = field(form, "id_issue_noticed");
      if (!issue.value) { setError(issue, "Please choose the issue you noticed."); ok = false; }
      var notes = field(form, "id_notes");
      if (notes.value.length > 300) { setError(notes, "Notes can be at most 300 characters."); ok = false; }
      var date = field(form, "id_date");
      if (date.value && new Date(date.value) > new Date()) { setError(date, "Date cannot be in the future."); ok = false; }
      return ok;
    },
    signup: function (form) {
      var ok = true;
      var user = field(form, "id_username");
      if (user.value.trim().length < 4) { setError(user, "Username must be at least 4 characters."); ok = false; }
      var email = field(form, "id_email");
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.value)) { setError(email, "Enter a valid email address."); ok = false; }
      var p1 = field(form, "id_password1"), p2 = field(form, "id_password2");
      if (p1.value.length < 8) { setError(p1, "Password must be at least 8 characters."); ok = false; }
      else if (/^\d+$/.test(p1.value)) { setError(p1, "Password cannot be only numbers."); ok = false; }
      if (p1.value !== p2.value) { setError(p2, "Passwords do not match."); ok = false; }
      return ok;
    }
  };

  document.querySelectorAll("form[data-validate]").forEach(function (form) {
    var rule = rules[form.dataset.validate];
    if (!rule) return;
    form.addEventListener("submit", function (e) {
      form.querySelectorAll(".js-error").forEach(function (el) { el.remove(); });
      form.querySelectorAll(".invalid").forEach(function (el) { el.classList.remove("invalid"); });
      if (!rule(form)) { e.preventDefault(); var first = form.querySelector(".invalid"); if (first) first.focus(); }
    });
    form.querySelectorAll("input, select, textarea").forEach(function (el) {
      el.addEventListener("input", function () { clearError(el); });
    });
  });
});
