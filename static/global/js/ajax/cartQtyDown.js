$(document).on("click", ".cart_quantity_down", function (e) {
  e.preventDefault();
  let container = $(this).closest(".cart_quantity_button");
  let product_id = container.find(".id").attr("id");
  let prd_session = sessionStorage.getItem("products_session");
  let total_qty = 0;
  let products_session = JSON.parse(prd_session);
  let tr = $(this).closest(`#product-${product_id}`);
  for (let key in products_session) {
    if (key === product_id) {
      products_session[key].qty -= 1;
      container.find(".cart_quantity_input").val(products_session[key].qty);
      if (products_session[key].qty < 1) {
        $(`#product-${product_id}`).remove();
        delete products_session[key];
      }
    }
  }
  for (let key in products_session) {
    total_qty += products_session[key].qty;
  }
  $(".cart_qty").text(total_qty);
  if(Object.keys(products_session).length === 0) {
    sessionStorage.clear()
  } else {
    sessionStorage.setItem("products_session", JSON.stringify(products_session));
    sessionStorage.setItem("total_qty_session", total_qty);
  }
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
    success: function (data) {
      if (data.success) {
        for (let key in data.products_session) {
          if (key === product_id) {
            tr.find(".cart_total_price").text(
              `$${parseFloat(data.products_session[key].total_price).toFixed(1)}`,
            );
          }
        }
        $("#cart_sub_total").text(`$${data.cart_sub_total}`);
        $("#cart_sub_total_tax").text(`$${data.cart_sub_total_tax}`);
      }
    },
  });
});
//detail_qty_down
$(document).on("click", ".detail_cart_quantity_down", function(e) {
  e.preventDefault()
  let qty_input = $(this).closest(".cart_quantity_button").find(".cart_quantity_input")
  if(parseInt(qty_input.val()) > 1) {
    let down = parseInt(qty_input.val()) - 1
    qty_input.val(down)
  } else qty_input.val(0)
})