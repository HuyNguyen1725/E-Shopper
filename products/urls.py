from django.urls import path
from . import views

urlpatterns = [
    path("account/my_product/", views.user_products, name="my_product"),
    path("account/create_product/", views.create_products, name="create_product"),
    path("account/edit_product/<int:product_id>", views.edit_product, name="edit_product"),
    path("account/delete_product/<int:product_id>", views.delete_product, name="delete_product"),
    path("cart/", views.product_cart, name="cart"),
    path("checkout/", views.checkout, name="checkout"),
    path("product_detail/<int:product_id>", views.product_detail, name="product_detail"),
    path("products_search/", views.products_search, name="products_search")
]