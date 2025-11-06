from django.db import models

from django.utils.text import slugify
from django.contrib.auth.models import User


class Tag(models.Model):
    name=models.CharField()



class Article(models.Model):
     title=models.CharField()
     slug=models.SlugField(unique=True, blank=True, null=True)
     context=models.CharField()
     tags=models.ManyToManyField(Tag, blank=True)
     created_at=models.DateField(auto_now_add=True)
     author=models.CharField(blank=True, null=True, default='soliha')

     user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)

     def save(self, *args, **kwargs):
         if not self.slug:
             base_slug = slugify(self.title)
             unique_slug = base_slug
             count = 1
             while Article.objects.filter(slug=unique_slug).exists():
                 unique_slug = f"{base_slug}-{count}"
                 count += 1
             self.slug = unique_slug

         super().save(*args, **kwargs)





