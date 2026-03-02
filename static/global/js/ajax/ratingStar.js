$(".ratings_stars").hover(
  function () {
    $(this).prevAll().addBack().addClass("ratings_hover");
  },
  function () {
    $(this).prevAll().addBack().removeClass("ratings_hover");
  },
);

$(".ratings_stars").click(function () {
  const checkLogin = window.IS_AUTHENTICATED
  const blogId = window.BLOG_ID
  if (checkLogin) {
    var rate = $(this).find("input").val();
    alert(rate);
    if ($(this).hasClass("ratings_over")) {
      $(this).removeClass("ratings_over");
    } else $(this).prevAll().addBack().addClass("ratings_over");
    $.ajax({
      type: "POST",
      headers: {
        "Content-Type": "application/x-www-form-urlencoded",
        "X-CSRFToken": window.getCookie("csrftoken"),
      },
      url: window.RATE_URL,
      data: {
        rate: rate,
        blog_id: blogId,
        author_id: window.USER_ID,
      },
      success: function (data) {
        if(data.success) {
          alert("Cảm ơn đã đánh giá!");
        } else {
          alert("Vui lòng đăng nhập!")
          window.location.href = window.LOGIN_URL
        }
      },
    });
  }
});
