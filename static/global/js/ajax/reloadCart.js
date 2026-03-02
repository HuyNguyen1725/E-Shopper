$("#cart_show").click(function () {
  let products_ss = sessionStorage.getItem("products_session");
  let total_qty = sessionStorage.getItem("total_qty_session");
  $.ajax({
    url: window.CART_URL,
    type: "POST",
    headers: {
      "X-CSRFToken": window.getCookie("csrftoken"),
    },
    data: {
      products_session: JSON.stringify(products_ss),
      total_qty_session: total_qty,
    },
    success: function () {},
  });
});
