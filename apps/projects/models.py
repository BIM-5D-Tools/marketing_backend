import uuid
from django.db import models
from ckeditor.fields import RichTextField
from django.utils.text import slugify
from unidecode import unidecode

class ProjectCategory(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
        verbose_name="ID (UUID)"
    )
    name = models.CharField("Tên danh mục", max_length=255)
    summary = models.CharField("Tóm tắt", max_length=255, blank=True, null=True)
    slug = models.SlugField("Slug", unique=True)
    created_at = models.DateTimeField("Ngày tạo", auto_now_add=True)
    updated_at = models.DateTimeField("Ngày cập nhật", auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Danh mục Dự án"
        verbose_name_plural = "Danh mục Dự án"

    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        # Tự động tạo slug nếu để trống
        if not self.slug and self.name:
            # Chuyển tiếng Việt có dấu -> không dấu và tạo slug, giới hạn tối đa 200 ký tự
            base_slug = slugify(unidecode(self.name))[:200]
            slug = base_slug
            counter = 1
            while ProjectCategory.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug[:190]}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)
    
    def __str__(self):
        return self.name

class Project(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
        verbose_name="ID (UUID)"
    )
    category = models.ForeignKey(ProjectCategory, related_name="projects", on_delete=models.CASCADE)
    title = models.CharField("Tên dự án", max_length=255)
    slug = models.SlugField("Slug", unique=True)
    investor = models.CharField("Chủ đầu tư", max_length=200, blank=True)
    address = models.CharField("Địa điểm", max_length=255, blank=True)
    thumbnail = models.ImageField("Ảnh đại diện", upload_to="projects/")
    is_featured = models.BooleanField("Dự án tiêu biểu", default=True)
    content=RichTextField("Nội dung", blank=True, null=True)
    created_at = models.DateTimeField("Ngày tạo", auto_now_add=True)
    updated_at = models.DateTimeField("Ngày cập nhật", auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Hồ sơ Dự án"
        verbose_name_plural = "Hồ sơ Dự án"

    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        # Tự động tạo slug nếu để trống
        if not self.slug and self.title:
            # Chuyển tiếng Việt có dấu -> không dấu và tạo slug, giới hạn tối đa 200 ký tự
            base_slug = slugify(unidecode(self.title))[:200]
            slug = base_slug
            counter = 1
            while ProjectCategory.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug[:190]}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)