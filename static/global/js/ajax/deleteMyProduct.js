$(document).on("click", ".delete_my_product", function (e) {
  e.preventDefault();
  let container = $(this).closest(".my_cart_total");
  let prd_id = container.find("input").attr("id");
  let products_ss = sessionStorage.getItem("products_session");
  let products_session = JSON.parse(products_ss);
  let total_qty = 0;
  for (let key in products_session) {
    if (key === prd_id) {
      delete products_session[key];
    }
  }
  for (let key in products_session) {
    total_qty += products_session[key]["qty"];
  }
  sessionStorage.setItem("products_session", JSON.stringify(products_session));
  sessionStorage.setItem("total_qty_session", total_qty);
  $.ajax({
    url: window.CART_URL,
    type: "POST",
    headers: {
      "X-CSRFToken": window.getCookie("csrftoken"),
    },
    data: {
      products_session: JSON.stringify(products_session),
      total_qty_session: total_qty,
    },
  });
  window.location.href = $(this).attr("href");
});
