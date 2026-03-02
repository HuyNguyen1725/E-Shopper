from django import forms
from .models import Blog
from ckeditor_uploader.widgets import CKEditorUploadingWidget


class CreateBlogForm(forms.ModelForm):
    title = forms.CharField(widget=forms.TextInput(attrs={
        "class": "form-control"
    }), error_messages={"required": "Vui lòng nhập tiêu đề"})
    image = forms.ImageField(widget=forms.FileInput(attrs={
        "class": "form-control"
    }), error_messages={"required": "Vui lòng chọn hình ảnh"})
    description = forms.CharField(widget=forms.TextInput(attrs={
        "class": "form-control"
    }), error_messages={"required": "Vui lòng nhập mô tả"})
    content = forms.CharField(widget=CKEditorUploadingWidget())
    class Meta:
        model = Blog
        fields = ["title", "image", "description", "content"]
    
