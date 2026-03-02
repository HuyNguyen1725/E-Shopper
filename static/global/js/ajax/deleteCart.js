$(document).on("click", ".cart_quantity_delete", function (e) {
  e.preventDefault();
  let container = $(this).closest(".cart_delete");
  let prd_id = container.find("input").attr("id");
  let prd_session = sessionStorage.getItem("products_session");
  let total_qty_session = sessionStorage.getItem("total_qty_session");
  $.ajax({
    url: window.CART_URL,
    type: "POST",
    headers: {
      "X-CSRFToken": window.getCookie("csrftoken"),
    },
    data: {
      product_id: prd_id,
      products_session: prd_session,
      total_qty_session: total_qty_session,
    },
    success: function (data) {
      if (data.success) {
        if(Object.keys(data.products_session).length === 0) {
          sessionStorage.clear()
        } else {
          let prd_sssion = JSON.stringify(data.products_session);
          sessionStorage.setItem("products_session", prd_sssion);
          sessionStorage.setItem("total_qty_session", data.total_qty_session);
        }
        $(".cart_qty").text(data.total_qty_session);
        $(`#product-${prd_id}`).remove();
        $("#cart_sub_total").text(data.cart_sub_total);
        $("#cart_sub_total_tax").text(data.cart_sub_total_tax);
      }
    },
  });
});
