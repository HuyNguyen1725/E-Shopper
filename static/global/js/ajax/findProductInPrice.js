$("#sl2").on("slide", function (event) {
  $.ajax({
    url: window.PRODUCT_SEARCH_URL,
    type: "POST",
    headers: {
      "X-CSRFToken": window.getCookie("csrftoken"),
    },
    data: {
      min_price: event.value[0],
      max_price: event.value[1],
    },
    success: function (data) {
      if (data.success) {
        html = "";
        for (let product of data.products) {
          let detail_url = `/products/product_detail/${product.id}`;
          html += `<div class="col-sm-4">
								<div class="product-image-wrapper">
									<div class="single-products">
											<div class="productinfo text-center">
												<img src="/media/products/${product.images[0]}" alt="" />
												<h2>${product.price}</h2>
												<p>${product.productname}</p>
												<a href="" class="btn btn-default add-to-cart"><i class="fa fa-shopping-cart"></i>Add to cart</a>
											</div>
											<div class="product-overlay">
												<div class="overlay-content">
													<input type="hidden" id="/media/products/${product.images[0]}">
													<a href="${detail_url}" class="btn btn-default detail-product"><i class="fa fa-info-circle"></i>Detail</a>
													<h2 id="prd_price">${product.price}</h2>
													<p id="prd_name">${product.productname}</p>
													<a href="" data-id="${product.id}" id="add-to-cart" class="btn btn-default add-to-cart"><i class="fa fa-shopping-cart"></i>Add to cart</a>
												</div>
											</div>
									</div>
									<div class="choose">
										<ul class="nav nav-pills nav-justified">
											<li><a href="#"><i class="fa fa-plus-square"></i>Add to wishlist</a></li>
											<li><a href="#"><i class="fa fa-plus-square"></i>Add to compare</a></li>
								
										</ul>
									</div>
								</div>
							</div>`;
        }
        $(".row.prd_search").html(html);
      }
    },
  });
});
