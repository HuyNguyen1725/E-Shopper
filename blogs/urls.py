from django.urls import path
from . import views

urlpatterns = [
    path("blog_list/", views.get_blog_list, name="blog_list"),
    path("create_blog/", views.create_blogs, name="create_blog"),
    path("blog_detail/<int:blog_id>", views.blog_detail, name="blog_detail"),
    path("detail/rate", views.detail_rate, name="detail_rate"),
    path("detail/comment", views.detail_comment, name="detail_comment")
]