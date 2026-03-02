from django.shortcuts import render
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.conf import settings
import json
from django.http import JsonResponse
from email.mime.image import MIMEImage
import os
from .models import History



def order(request):
    products = {}
    if request.method == "POST":
        user = request.user
        products_ss = request.POST.get("products_session")
        total_qty_session = request.POST.get("total_qty_session")
        if products_ss:
            total_cart_price = 0
            cart_sub_total_tax = 0
            products_session = json.loads(products_ss)
            request.session["products"] = products_session
            request.session["total_qty"] = total_qty_session
            for key, value in products_session.items():
                value["total_price"] = float(value["price"]) * int(value["qty"])
            for key, value in products_session.items():
                total_cart_price += value["total_price"]
            request.session["cart_sub_total"] = total_cart_price
            if total_cart_price > 0:
                cart_sub_total_tax = total_cart_price + 2
                request.session["cart_sub_total_tax"] = cart_sub_total_tax
            elif total_cart_price == 0:
                cart_sub_total_tax = 0
                request.session["cart_sub_total_tax"] = cart_sub_total_tax
            context = {
                "user": user,
                "products": products_session,
                "cart_sub_total": total_cart_price,
                "cart_sub_total_tax": cart_sub_total_tax
            }
            send_ss_order_email(user, context)
            for key, value in products_session.items():
                History.objects.create(user=user, email=user.email, name=value["productname"], price=value["price"])

            return JsonResponse({"success": True})
    products = request.session["products"]
    total_qty = request.session["total_qty"]
    cart_sub_total = request.session["cart_sub_total"]
    cart_sub_total_tax = request.session["cart_sub_total_tax"]
    return render(request, "emails/order_success.html", {"products": products, "cart_sub_total": cart_sub_total, "cart_sub_total_tax": cart_sub_total_tax})
            

            


def send_ss_order_email(user, context):
    subject = 'Chúc mừng quý khách đặt hàng thành công!'
    from_email = settings.DEFAULT_FROM_EMAIL
    to = [user.email]
    text_content = f"Chào {user.username}, cảm ơn quý khách đã đặt hàng."
    html_content = render_to_string("emails/order_success.html", context)

    msg = EmailMultiAlternatives(subject, text_content, from_email, to)
    msg.attach_alternative(html_content, "text/html")
    products = context["products"]
    for key, value in products.items():
        img_url = value["productimage"]
        prd_img = f"products/{img_url}"
        img_path = os.path.join(settings.MEDIA_ROOT, prd_img)
        with open(img_path, "rb") as f:
            img = MIMEImage(f.read())
            img.add_header("Content-ID", f"<{key}>")
            img.add_header("Content-Disposition", "inline", filename=os.path.basename(img_path))
            msg.attach(img)
    msg.send()