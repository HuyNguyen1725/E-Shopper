from django.shortcuts import render, redirect
from .form import CreateBlogForm
from .models import Blog, Rates, Comments
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from products.models import Category
from my_project.decorators import non_superuser_required

@non_superuser_required
def create_blogs(request):
    if request.method == "POST":
        user = request.user
        blog_form = CreateBlogForm(request.POST, request.FILES)
        if blog_form.is_valid():
            blog = blog_form.save(commit=False)
            blog.author = user
            blog.save()
            return redirect("blog_list")
    else:
        blog_form = CreateBlogForm()
    categories = Category.objects.all()
    return render(request, "blogs/create_blog.html", {
        "form": blog_form,
        "categories": categories
    })


def get_blog_list(request):
    blog_list = Blog.objects.all().order_by("-created_at")
    paginator = Paginator(blog_list, 3)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    categories = Category.objects.all()
    return render(request, "blogs/blog_list.html", {
        "page_obj": page_obj, 
        "paginator": paginator,
        "categories": categories
    })


def blog_detail(request, blog_id):
    blog = Blog.objects.get(id=blog_id)
    comments = blog.comments.filter(parent__isnull=True).prefetch_related("replies")
    categories = Category.objects.all()
    return render(request, "blogs/blog_detail.html", {
        "blog": blog, 
        "comments": comments,
        "categories": categories
    })

@non_superuser_required
def detail_rate(request):
    if request.method == "POST":
        blog_id = request.POST.get("blog_id")
        rate = request.POST.get("rate")
        author_id = request.POST.get("author_id")
        try:
            blog = Blog.objects.get(id=blog_id)
            Rates.objects.create(blog=blog, rate=int(rate), author_id=author_id)
            return JsonResponse({"success": True})
        except Blog.DoesNotExist:
            return JsonResponse({"success": False, "error": "Blog not found"})
    return JsonResponse({"success": False, "error": "Invalid request"})


@csrf_exempt
def detail_comment(request):
    if request.method == "POST":
        blog_id = request.POST.get("blog_id")
        blog = Blog.objects.get(id=blog_id)
        comment = request.POST.get("comment")
        parent = request.POST.get("parent_id") or None
        if request.user.is_authenticated:
            user = request.user
            userName = user.username
            userId = user.id
            userImage = user.avatar.url if request.user.avatar else ""
            data = {
                "comment": comment,
                "author_name": userName,
                "author_image": userImage,
                "blog_id": blog_id,
                "author_id": userId,
                "parent_id": parent
            }
            try:
                new_comment = Comments.objects.create(**data)
                comment_data = Comments.objects.filter(id=new_comment.id).values().first()
                return JsonResponse({"success": True, "comments": comment_data})
            except Comments.DoesNotExist:
                return JsonResponse({"success": False, "error": "Cmt not found"})
        return JsonResponse({"success": False, "error": "Không tìm thấy user"})
    return JsonResponse({"success": False, "error": "Invalid request"})