# apps/news/models.py
import uuid
from django.db import models
from django.utils.text import slugify
from ckeditor.fields import RichTextField
from unidecode import unidecode


class NewsArticle(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
        verbose_name="ID (UUID)"
    )
    title = models.CharField("Tiêu đề tin tức", max_length=255)
    slug = models.SlugField("Slug URL", max_length=255, unique=True, blank=True)
    summary = models.TextField("Tóm tắt")
    content = RichTextField("Nội dung", blank=True, null=True)
    thumbnail = models.ImageField("Ảnh đại diện", upload_to="news/")
    is_featured = models.BooleanField("Tin tiêu điểm", default=False)
    created_at = models.DateTimeField("Ngày đăng", auto_now_add=True)
    updated_at = models.DateTimeField("Ngày cập nhật", auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Tin tức & Sự kiện"
        verbose_name_plural = "Tin tức & Sự kiện"

    def save(self, *args, **kwargs):
        # Tự động tạo slug nếu để trống
        if not self.slug and self.title:
            # Chuyển tiếng Việt có dấu -> không dấu và tạo slug, giới hạn tối đa 200 ký tự
            base_slug = slugify(unidecode(self.title))[:200]
            slug = base_slug
            counter = 1
            while NewsArticle.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug[:190]}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title