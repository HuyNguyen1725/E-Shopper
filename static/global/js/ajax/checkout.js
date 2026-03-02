$("#order_checkout").click(function (e) {
  e.preventDefault();
  products_ss = sessionStorage.getItem("products_session");
  total_qty = sessionStorage.getItem("total_qty_session");
  if(total_qty && total_qty !== 0 && total_qty !== undefined) {
      sessionStorage.clear()
    alert("Vui lòng chờ trong giây lát!")
    $.ajax({
      url: window.ORDER_URL,
      type: "POST",
      headers: {
        "X-CSRFToken": window.getCookie("csrftoken"),
      },
      data: {
        products_session: products_ss,
        total_qty_session: total_qty,
      },
      success: function (data) {
        if (data.success) {
          alert("Đặt hàng thành công!")
          $.ajax({
            url: window.CART_URL,
            type: "POST",
            headers: {
              "X-CSRFToken": window.getCookie("csrftoken"),
            },
            data: {
              products_session: JSON.stringify({}),
              total_qty_session: 0,
            },
            success: function(data) {
              if(data.success) {
                $("#cart_sub_total").text(data.cart_sub_total)
                $("#cart_sub_total_tax").text(data.cart_sub_total_tax)
              }
            }
          })
          $(".cart_body").remove()
        } else alert("Đặt hàng không thành công")
      },
    });
  } else {
    alert("Giỏ hàng trống!")
    window.location.href = window.HOME_URL
  }
});

$(document).on("click", "#redirect_checkout", function(e) {
  e.preventDefault()
  let total_qty_session = sessionStorage.getItem("total_qty_session")
  if(!total_qty_session) {
    alert("Giỏ hàng trống!")
    window.location.href = window.HOME_URL
  } else window.location.href = window.CHECKOUT_URL
})
