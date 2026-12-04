// Мобильное меню
document.addEventListener("DOMContentLoaded", function () {
  var toggle = document.querySelector(".menu-toggle");
  var nav = document.getElementById("nav");
  if (toggle && nav) {
    toggle.addEventListener("click", function () {
      nav.classList.toggle("open");
    });
  }

  // Валидация форм регистрации / входа на стороне клиента
  var form = document.getElementById("auth-form");
  if (!form) return;
  var errorBox = document.getElementById("form-error");

  form.addEventListener("submit", function (e) {
    var mode = form.dataset.mode;
    var username = form.querySelector("[name=username]").value.trim();
    var message = "";

    if (!username) {
      message = "Введите имя пользователя.";
    } else if (mode === "login") {
      if (!form.querySelector("[name=password]").value) {
        message = "Введите пароль.";
      }
    } else {
      var p1 = form.querySelector("[name=password1]").value;
      var p2 = form.querySelector("[name=password2]").value;
      if (p1.length < 8) {
        message = "Пароль должен содержать минимум 8 символов.";
      } else if (p1 !== p2) {
        message = "Пароли не совпадают.";
      }
    }

    if (message) {
      e.preventDefault();
      errorBox.textContent = message;
    } else {
      errorBox.textContent = "";
    }
  });
});
