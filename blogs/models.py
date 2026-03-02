from django.db import models
from django.utils import timezone
from users.models import User
from ckeditor_uploader.fields import RichTextUploadingField


class Blog(models.Model):
    title = models.CharField(max_length=150)
    image = models.ImageField(upload_to="blogs", null=True, blank=True)
    description = models.CharField(max_length=150)
    content = RichTextUploadingField()
    created_at = models.DateTimeField(default=timezone.now)
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="blogs")
    def __str__(self):
        return self.title

class Rates(models.Model):
    rate = models.IntegerField()
    blog = models.ForeignKey(Blog, on_delete=models.CASCADE, related_name="rates")
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="rates")
    created_at = models.DateTimeField(default=timezone.now)

class Comments(models.Model):
    comment = models.TextField()
    author_name = models.TextField()
    author_image = models.TextField()
    blog = models.ForeignKey(Blog, on_delete=models.CASCADE, related_name="comments")
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="comments")
    level = models.IntegerField(default=0)
    parent = models.ForeignKey("self", on_delete=models.CASCADE, null=True, blank=True, related_name="replies")
    created_at = models.DateTimeField(default=timezone.now)