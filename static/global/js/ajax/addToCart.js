//FeatureItems
$(document).on("click", "#add-to-cart", function (e) {
  e.preventDefault();
  const container = $(this).closest(".overlay-content");
  let product_id = $(this).attr("data-id");
  let productname = container.find("#prd_name").text();
  let price = container.find("#prd_price").text().replace("$", "");
  let productimage = container.find("input").attr("id");
  let products_ss = sessionStorage.getItem("products_session");
  let total_qty = 0;

  products = JSON.parse(products_ss) || {};

  if (products[product_id]) {
    products[product_id].qty += 1;
  } else {
    products[product_id] = {
      productname: productname,
      productimage: productimage,
      price: price,
      qty: 1,
    };
  }
  Object.values(products).forEach((prd) => {
    total_qty += prd["qty"];
  });
  let products_session = JSON.stringify(products);
  sessionStorage.setItem("products_session", products_session);
  sessionStorage.setItem("total_qty_session", total_qty);
  $(".cart_qty").text(total_qty);
  $.ajax({
    url: window.CART_URL,
    type: "POST",
    headers: {
      "X-CSRFToken": window.getCookie("csrftoken"),
    },
    data: {
      products_session: products_session,
      total_qty_session: total_qty,
    },
    success: function () {},
  });
});
//RecommendedItem
$(document).on("click", "#rcm_add-to-cart", function(e) {
  e.preventDefault();
  const container = $(this).closest(".recommended-item-container");
  let product_id = $(this).attr("data-id");
  let productname = container.find(".rcm-prd-name").text();
  let price = container.find(".rcm-prd-price").text().replace("$", "");
  let productimage = container.find("input").attr("id");
  let products_ss = sessionStorage.getItem("products_session");
  let total_qty = 0;

  products = JSON.parse(products_ss) || {};

  if (products[product_id]) {
    products[product_id].qty += 1;
  } else {
    products[product_id] = {
      productname: productname,
      productimage: productimage,
      price: price,
      qty: 1,
    };
  }
  Object.values(products).forEach((prd) => {
    total_qty += prd["qty"];
  });
  let products_session = JSON.stringify(products);
  sessionStorage.setItem("products_session", products_session);
  sessionStorage.setItem("total_qty_session", total_qty);
  $(".cart_qty").text(total_qty);
  $.ajax({
    url: window.CART_URL,
    type: "POST",
    headers: {
      "X-CSRFToken": window.getCookie("csrftoken"),
    },
    data: {
      products_session: products_session,
      total_qty_session: total_qty,
    },
    success: function () {},
  });
})
//detail_addToCart
$(document).on("click", "#detail_add-to-cart", function(e) {
  e.preventDefault()
  let container = $(this).closest(".detail-product-information")
  let qty_input = parseInt(container.find(".cart_quantity_input").val())
  let product_name = container.find(".prd_name").val()
  let product_id = container.find(".prd_id").val()
  let product_price = parseInt(container.find(".prd_price").val())
  let product_img = container.find(".prd_img").val()
  let prd_ss = sessionStorage.getItem("products_session")
  let products_session = JSON.parse(prd_ss)||{}
  let total_qty = 0
  
  if(qty_input > 0) {
    if(products_session[product_id]) {
      products_session[product_id].qty += qty_input
    } else {
      products_session[product_id] = {
        productname: product_name,
        productimage: product_img,
        price: product_price,
        qty: qty_input,
    }
    }
    for(let key in products_session) {
      total_qty += parseInt(products_session[key].qty)
    }
    sessionStorage.setItem("products_session", JSON.stringify(products_session))
    sessionStorage.setItem("total_qty_session", total_qty)
    $(".cart_qty").text(total_qty)
  }
  $.ajax({
    url: window.CART_URL,
    type: "POST",
    headers: {
      "X-CSRFToken": window.getCookie("csrftoken")
    },
    data: {
      products_session: JSON.stringify(products_session),
      total_qty_session: total_qty
    },
    success: function(){}
  })
})




