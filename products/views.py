from django.shortcuts import render, redirect, get_object_or_404
from .models import Product, Category, Brand
from .forms import CreateProductForm, EditProductForm, SearchProductForm
import os
import json
from django.conf import settings
from PIL import Image
from django.http import JsonResponse
from users.forms import RegisterForm
from django.core.paginator import Paginator


products_url = f"{settings.MEDIA_URL}/products/"

def load_image(products):
    for p in products:
        p.images = json.loads(p.images) if p.images else []

def user_products(request):
    user = request.user
    products = user.products.all()
    for p in products:
        p.images = json.loads(p.images) if p.images else []
    return render(request, "products/product_list.html", {"products": products})

def products_search(request):
    products = Product.objects.all()
    load_image(products)
    search_name = request.GET.get("name")
    brandId = request.GET.get("brandId")
    if search_name:
        products = Product.objects.filter(productname__contains=search_name)
        load_image(products)
    else:
        products = Product.objects.all()
        load_image(products)
    
    form = SearchProductForm(request.GET)

    if form.is_valid():
        name = form.cleaned_data.get("name")
        price = form.cleaned_data.get("price")
        category = form.cleaned_data.get("category")
        brand = form.cleaned_data.get("brand")
        if name:
            products = products.filter(productname__icontains=name)
            load_image(products)
        if category:
            products = products.filter(category=category)
            load_image(products)
        if brand:
            products = products.filter(brand=brand)
            load_image(products)
        if price:
            products = products.filter(price__gte=price)
            load_image(products)

    else:
        products = Product.objects.all()
        for p in products:
            p.images = json.loads(p.images) if p.images else []
    
    if request.method == "POST":
        min_price = int(request.POST.get("min_price"))
        max_price = int(request.POST.get("max_price"))
        products = Product.objects.filter(price__range=(min_price, max_price))
        result = []
        for p in products:
            result.append({
                "id": p.id,
                "productname": p.productname,
                "price": p.price,
                "images": json.loads(p.images) if p.images else []
            })


        
        return JsonResponse({"success": True, "products": result})
    if brandId:
        products = Product.objects.filter(brand_id=brandId)
        load_image(products)
    categories = Category.objects.all()
    form = SearchProductForm()
    paginator = Paginator(products, 6)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)
    brands = Brand.objects.prefetch_related("products")
    
    return render(request, "products/products_search.html", {
        "products": products, 
        "form": form, 
        "page_obj": page_obj, 
        "paginator": paginator,
        "categories": categories,
        
    })

def product_detail(request, product_id):
    product = Product.objects.get(id=product_id)
    product.images = json.loads(product.images) if product.images else []
    return render(request, "products/product_detail.html", {"product": product})


def create_products(request):
    if request.method == "POST":
        form = CreateProductForm(request.POST, request.FILES)
        
        
        files = request.FILES.getlist("images")
        errors = {}
        for file in files:
            if file.content_type not in ["image/jpeg", "image/png"]:
                errors["images"] = f"{file.name} không phải là ảnh hợp lệ (jpg, jpeg)."
                break
            if file.size > 1 * 1024 * 1024:
                errors["images"] = f"{file.name} vượt quá 1MB."
                break
        if errors:
            return JsonResponse({"success": True, "errors": errors})
        
        saved_filenames = []
        for file in files:
            filename = file.name.replace(" ", "_")
            base, ext = os.path.splitext(filename)
            ext = ext.lower()
            
            save_folder = os.path.join(settings.MEDIA_ROOT, "products")

            os.makedirs(save_folder, exist_ok=True)

            original_path = os.path.join(save_folder, f"{base}{ext}")

            with open(original_path, "wb+") as dest:
                for chunk in file.chunks():
                    dest.write(chunk)
            saved_filenames.append(f"{base}{ext}")

            img = Image.open(original_path)

            for size in [100, 200]:
                img_copy = img.copy()
                img_copy.thumbnail((size, size))
                resized_name = f"{size}_{base}{ext}"
                resized_path = os.path.join(save_folder, resized_name)
                img_copy.save(resized_path)
            
    
        if form.is_valid():
            productname = form.cleaned_data.get("productname")
            price = form.cleaned_data.get("price")
            product = form.save(commit=False)
            product.productname = productname
            product.price = price
            product.images = json.dumps(saved_filenames)
            product.user = request.user
            product.detail = form.cleaned_data.get("detail")
            if form.cleaned_data.get("categorychoice"):
                product.category = form.cleaned_data.get("categorychoice")
            else:
                product.category = Category.objects.create(name=form.cleaned_data.get("categorytext"))
            if form.cleaned_data.get("brandchoice"):
                product.brand = form.cleaned_data.get("brandchoice")
            else:
                product.brand = Brand.objects.create(
                    name=form.cleaned_data.get("brandtext"), 
                    category=Category.objects.create(name=form.cleaned_data.get("categorytext")) 
                ) if form.cleaned_data.get("categorytext") else Brand.objects.create(
                    name=form.cleaned_data.get("brandText"),
                    category=form.cleaned_data.get("brandchoice")
                )
            product.save()
            return JsonResponse({"success": True})
        return JsonResponse({"success": False, "error": "Không lưu được"})
    create_prd_form = CreateProductForm()

    return render(request, "products/create_product.html", {"form": create_prd_form})

def edit_product(request, product_id):
    if request.method == "POST":
        product = Product.objects.get(id=product_id)
        form = EditProductForm(request.POST)
        if form.is_valid():
            if form.cleaned_data.get("productname"):
                product.productname = form.cleaned_data.get("productname")
            if form.cleaned_data.get("price"):
                product.price = form.cleaned_data.get("price")
            if form.cleaned_data.get("categorytext"):
                product.category = Category.objects.create(name=form.cleaned_data.get("categorytext"))
            else:
                product.category = form.cleaned_data.get("categorychoice")
            if form.cleaned_data.get("brandtext"):
                product.brand = Brand.objects.create(
                    name=form.cleaned_data.get("brandtext"),
                    category=Category.objects.create(name=form.cleaned_data.get("categorytext"))
                ) if form.cleaned_data.get("categorytext") else Brand.objects.create(
                    name=form.cleaned_data.get("brandtext"),
                    category=form.cleaned_data.get("categorychoice")
                )
            else:
                product.brand = form.cleaned_data.get("brandchoice")
            if form.cleaned_data.get("detail"):
                product.detail = form.cleaned_data.get("detail")
            product.save()
            return redirect("my_product")
        return JsonResponse({"success": False, "error": "không tìm thấy sản phẩm"})
    else:
        form = EditProductForm()
    return render(request, "products/edit_product.html", {"form": form})

def delete_product(request, product_id):
    product = Product.objects.get(id=product_id)
    product.delete()
    return redirect("my_product")

def home_product(request):
    products = Product.objects.order_by("-created_at")[:6]
    for p in products:
        p.images = json.loads(p.images) if p.images else []
    category_products = Category.objects.prefetch_related("products")
    for category in category_products:
        for product in category.products.all():
            product.images = json.loads(product.images) if product.images else []
    categories = Category.objects.all()
    product_slide = Product.objects.filter(
        productname__in=["Xe máy2", "Xe Bmw2", "Xe Merc2"]
    )
    for p in product_slide:
        p.images = json.loads(p.images) if p.images else []
    fk_brand = Brand.objects.prefetch_related("products")
    return render(request, "index.html", {
        "products": products, 
        "category_products": category_products,
        "categories": categories,
        "product_slide": product_slide,
        "brands": fk_brand
    })

def product_cart(request):
    products = {}
    total_qty = 0
    cart_sub_total = 0
    cart_sub_total_tax = 0
    if request.method == "POST":
        products_session = request.POST.get("products_session")
        total_qty_session = request.POST.get("total_qty_session")
        prd_id = request.POST.get("product_id")

        if products_session and total_qty_session and not prd_id:
            total_cart_price = 0
            prds = json.loads(products_session)
            total_qty_s = json.loads(total_qty_session)
            for key, value in prds.items():
                value["total_price"] = float(value["price"]) * int(value["qty"])
            for key, value in prds.items():
                total_cart_price += value["total_price"]

            request.session["products"] = prds
            request.session["total_qty"] = total_qty_s
            request.session["cart_sub_total"] = total_cart_price
            if total_cart_price > 0:
                request.session["cart_sub_total_tax"] = total_cart_price + 2
            elif total_cart_price == 0:
                request.session["cart_sub_total_tax"] = 0
            total_cart_price_tx = request.session["cart_sub_total_tax"]
            return JsonResponse({
                "success": True, 
                "products_session": prds, 
                "cart_sub_total": float(total_cart_price), 
                "cart_sub_total_tax": float(total_cart_price_tx)
            })
        
        if prd_id:
            total_qty_ss = 0
            products_ss = json.loads(products_session)
            total_cart_price_ud = 0
            products_ss.pop(prd_id, None)

            for key, value in products_ss.items():
                total_qty_ss += int(value["qty"])

            for key, value in products_ss.items():
                value["total_price"] = float(value["price"]) * int(value["qty"])
            for key, value in products_ss.items():
                total_cart_price_ud += float(value["total_price"])
            request.session["products"] = products_ss
            request.session["total_qty"] = total_qty_ss
            request.session["cart_sub_total"] = total_cart_price_ud
            if total_cart_price_ud > 0:
                request.session["cart_sub_total_tax"] = total_cart_price_ud + 2
            elif total_cart_price_ud == 0:
                request.session["cart_sub_total_tax"] = 0
            cart_sub_total_tx = request.session.get("cart_sub_total_tax")
            return JsonResponse({
                "success": "True", 
                "products_session": products_ss,
                "total_qty_session": total_qty_ss, 
                "cart_sub_total": float(total_cart_price_ud), 
                "cart_sub_total_tax": float(cart_sub_total_tx)
            })

    products = request.session.get("products")
    total_qty = request.session.get("total_qty")
    cart_sub_total = request.session.get("cart_sub_total")
    cart_sub_total_tax = request.session.get("cart_sub_total_tax")
    return render(request, "cart.html", {
        "products": products, 
        "total_qty": total_qty, 
        "cart_sub_total": cart_sub_total, 
        "cart_sub_total_tax": cart_sub_total_tax, 
        "PRODUCTS_URL": products_url
    })

def checkout(request):
    products_session = {}
    if request.method == "POST":
        products_session = request.session["products"]
        register_form = RegisterForm(request.POST, request.FILES)
        if register_form.is_valid():
            user = register_form.save(commit=False)
            user.set_password(register_form.cleaned_data.get("password"))
            user.is_superuser = False
            user.is_staff = False
            user.save()
    
    register_form = RegisterForm()

    products_session = request.session.get("products")
    cart_sub_total = request.session.get("cart_sub_total")
    cart_sub_total_tax = request.session.get("cart_sub_total_tax")
    return render(request, "checkout.html", {
        "products": products_session, 
        "cart_sub_total": cart_sub_total, 
        "cart_sub_total_tax": cart_sub_total_tax, 
        "form": register_form,
        "PRODUCTS_URL": products_url
    })

