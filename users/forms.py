from django import forms
from .models import User
from .models import Country
from django.contrib.auth.forms import UserCreationForm

class RegisterForm(forms.ModelForm):
    avatar = forms.ImageField(widget=forms.ClearableFileInput(attrs={"class": "form-control"}),error_messages={"required": "Vui lòng chọn ảnh đại diện"})
    username = forms.CharField(max_length=150, widget=forms.TextInput(attrs={
        "class": "form-control"
    }), error_messages={"required": "Vui lòng nhập tên"})
    confirm_password = forms.CharField(widget=forms.PasswordInput(attrs={
        "class": "form-control",
        "placeholder": "Password"
    }))
    password = forms.CharField(widget=forms.PasswordInput(attrs={
        "class": "form-control",
        "placeholder": "Password"
    }), error_messages={"required": "Vui lòng nhập mật khẩu"})
    email = forms.EmailField(widget=forms.EmailInput(attrs={
        "class": "form-control"
    }), error_messages={"required": "Vui lòng nhập Email"})
    first_name = forms.CharField(widget=forms.TextInput(attrs= {
        'class': 'form-control'
    }), error_messages={"required": "Vui lòng nhập tên"})
    last_name = forms.CharField(widget=forms.TextInput(attrs={
        'class': 'form-control'
    }), error_messages={"required": "Vui lòng nhập họ"})
    id_country = forms.ModelChoiceField(queryset=Country.objects.all(), widget=forms.Select(attrs={
        "class": "form-select"
    }), error_messages={"required:": "Vui lòng chọn quốc gia"})
    class Meta:
        model = User
        fields = ["username", "email", "password", "id_country", "first_name", "last_name"]

    def clean(self):
        cleaned_data = super().clean()
        pw = cleaned_data.get("password")
        confirm_pw = cleaned_data.get("confirm_password")
        if pw and confirm_pw and pw != confirm_pw:
            raise forms.ValidationError("Mật khẩu không khớp")
        return cleaned_data
    
    def clean_password(self):
        password = self.cleaned_data.get("password")
        if not password:
            raise forms.ValidationError("Vui lòng nhập mật khẩu")
        return password
    
    def clean_confirm_password(self):
        confirm_password = self.cleaned_data.get("password")
        if not confirm_password:
            raise forms.ValidationError("Vui lòng nhập mật khẩu")
        return confirm_password
    
    def clean_email(self):
        email = self.cleaned_data.get("email")
        if not email:
            raise forms.ValidationError("Vui lòng nhập email")
        return email
    
    def clean_avatar(self):
        avatar = self.cleaned_data["avatar"]
        if not avatar:
            raise forms.ValidationError("Chọn ảnh đại diện")
        elif not avatar.content_type.startswith("image"):
            raise forms.ValidationError("Sai định dạng ảnh")
        return avatar

class UpdateForm(forms.Form):
    avatar = forms.ImageField(widget=forms.ClearableFileInput(attrs={'class': 'form-control'}), required=False)
    username = forms.CharField(max_length=150, required=False)
    email = forms.EmailField(max_length=200, required=False)
    password = forms.CharField(widget=forms.PasswordInput(attrs={
        'class': 'form-control',
        'placeholder': "Password"
    }), required=False)
    confirm_password = forms.CharField(widget=forms.PasswordInput(attrs={
        'placeholder': 'Confirm Password'
    }), required=False)
    country = forms.ModelChoiceField(queryset=Country.objects.all(), required=False)

    def clean(self):
        cleaned_data = super().clean()
        pw = cleaned_data.get("password")
        confirm_pw = cleaned_data.get("confirm_password")
        if pw and confirm_pw and pw != confirm_pw:
            raise forms.ValidationError("Mật khẩu không khớp")
        return cleaned_data
    
    def clean_avatar(self):
        avatar = self.cleaned_data["avatar"]
        if not avatar:
            return avatar
        if not avatar.content_type.startswith("image"):
            raise forms.ValidationError("Không đúng định dạng")
        return avatar
    

    
    
    
class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = ("username", "email", "first_name", "last_name", "id_country", "avatar")