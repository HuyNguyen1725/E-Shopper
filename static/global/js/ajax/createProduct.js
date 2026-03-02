$("#productAjax").submit(function (e) {
  e.preventDefault();
  const formData = new FormData(this);
  $.ajax({
    url: window.CREATE_PRODUCT_URL,
    type: "POST",
    data: formData,
    processData: false,
    contentType: false,
    headers: {
      "X-CSRFToken": window.getCookie("csrftoken"),
    },
    success: function (data) {
      if (data.success) {
        alert("Tạo sản phẩm thành công!");
        $(".multiple-img-error").text(data.errors["images"]);
      }
    },
  });
});
