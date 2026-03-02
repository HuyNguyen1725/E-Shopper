$(".logout_btn").click(function (e) {
  e.preventDefault();
  sessionStorage.clear();
  window.location.href = window.LOG_OUT_URL;
});
