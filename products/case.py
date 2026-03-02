# if name and not any([category, price, brand]):
#             products = Product.objects.filter(productname__icontains=name)
#             load_image(products)
#         elif name and category and not any([price, brand]):
#             products = Product.objects.filter(productname__icontains=name, category=category)
#             load_image(products)
#         elif name and price and not any([category, brand]):
#             products = Product.objects.filter(productname__icontains=name, price=price)
#             load_image(products)
#         elif name and brand and not any([price, category]):
#             products = Product.objects.filter(productname__icontains=name, brand=brand)
#             load_image(products)
        
#         if price and not any([name, category, brand]):
#             products = Product.objects.filter(price__icontains=price)
#             load_image(products)
#         elif price and category and not any([name, brand]):
#             products = Product.objects.filter(price__icontains=price, category=category)
#             load_image(products)
#         elif price and name and not any([category, brand]):
#             products = Product.objects.filter(price__icontains=price, brand=brand)
#             load_image(products)
#         elif price and brand and not any([category, name]):
#             products = Product.objects.filter(price__icontains=price, productname__icontains=name)
#             load_image(products)
        
#         if category and not any([name, price, brand]):
#             products = Product.objects.filter(category=category)
#             load_image(products)
#         elif category and name and not any([price, brand]):
#             products = Product.objects.filter(category=category, productname__icontains=name)
#             load_image(products)
#         elif category and price and not any([name, brand]):
#             products = Product.objects.filter(category=category, price=price)
#             load_image(products)
#         elif category and brand and not any([name, price]):
#             products = Product.objects.filter(category=category, brand=brand)
#             load_image(products)

#         if brand and not any([name, price, category]):
#             products = Product.objects.filter(brand=brand)
#             load_image(products)
#         elif brand and name and not any([price, category]):
#             products = Product.objects.filter(brand=brand, productname__contains=name)
#             load_image(products)
#         elif brand and price and not any([name, category]):
#             products = Product.objects.filter(brand=brand, price=price)
#             load_image(products)
#         elif brand and category and not any([name, price]):
#             products = Product.objects.filter(brand=brand, category=category)
#             load_image(products)