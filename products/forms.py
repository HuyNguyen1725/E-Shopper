from django import forms
from .models import Product, Category, Brand

class CreateProductForm(forms.ModelForm):
    productname = forms.CharField(widget=forms.TextInput(attrs={
        "class": "form-control"
    }), error_messages={"required": "Vui lòng nhập tên sản phẩm"})
    price = forms.CharField(widget=forms.TextInput(attrs={
        "class": "form-control"
    }), error_messages={"required": "Vui lòng nhập giá sản phẩm"})
    categorytext = forms.CharField(widget=forms.TextInput(attrs={
        "class": "form-control"
    }), required=False)
    categorychoice = forms.ModelChoiceField(queryset=Category.objects.all(), widget=forms.Select(attrs={
        "class": "form-select"
    }), required=False)
    brandtext = forms.CharField(widget=forms.TextInput(attrs={
        "class": "form-control"
    }), required=False)
    brandchoice = forms.ModelChoiceField(queryset=Brand.objects.all(), widget=forms.Select(attrs={
        "class": "form-select"
    }), required=False)
    detail = forms.CharField(widget=forms.Textarea(attrs={
        "class": "form-control"
    }))

    class Meta:
        model = Product
        fields = ["productname", "price", "detail"]

    def __str__(self):
        return self.productname
    

class EditProductForm(forms.ModelForm):
    productname = forms.CharField(widget=forms.TextInput(attrs={
        "class": "form-control"
    }), required=False)
    price = forms.CharField(widget=forms.TextInput(attrs={
        "class": "form-control"
    }), required=False)
    categorytext = forms.CharField(widget=forms.TextInput(attrs={
        "class": "form-control"
    }), required=False)
    categorychoice = forms.ModelChoiceField(queryset=Category.objects.all(), widget=forms.Select(attrs={
        "class": "form-select"
    }), required=False)
    brandtext = forms.CharField(widget=forms.TextInput(attrs={
        "class": "form-control"
    }), required=False)
    brandchoice = forms.ModelChoiceField(queryset=Brand.objects.all(), widget=forms.Select(attrs={
        "class": "form-select"
    }), required=False)
    detail = forms.CharField(widget=forms.Textarea(attrs={
        "class": "form-control"
    }), required=False)

    class Meta:
        model = Product
        fields = ["productname", "price", "detail"]

    def __str__(self):
        return self.productname
    
class SearchProductForm(forms.Form):
    name = forms.CharField(widget=forms.TextInput(attrs={
        "class": "form-control",
        "placeholder": "Name"
    }), required=False)
    price = forms.CharField(widget=forms.TextInput(attrs={
        "class": "form-control",
        "placeholder": "Price"
    }), required=False)
    category = forms.ModelChoiceField(queryset=Category.objects.all(), widget=forms.Select(attrs={
        "class": "form-select",
        "placeholder": "Category"
    }), required=False, empty_label="Category")
    brand = forms.ModelChoiceField(queryset=Brand.objects.all(), widget=forms.Select(attrs={
        "class": "form-select",
        "placeholder": "Brand"
    }), required=False, empty_label="Brand")

