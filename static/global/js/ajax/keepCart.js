$(window).on("pageshow", function () {
  let total_qty_session = sessionStorage.getItem("total_qty_session");
  $(".cart_qty").text(total_qty_session);
});
