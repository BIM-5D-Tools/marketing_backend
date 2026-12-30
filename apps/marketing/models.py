import uuid
from django.db import models
from ckeditor.fields import RichTextField

class SiteConfig(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
        verbose_name="ID (UUID)"
    )
    brand_name = models.CharField("Tên thương hiệu", max_length=150, default="TECHBUILDING")
    sub_title = models.CharField("Phụ đề", max_length=200, default="CONSULTING & CONSTRUCTION")
    logo = models.ImageField("Logo Website", upload_to="branding/", blank=True, null=True)
    hotline = models.CharField("Hotline", max_length=50, default="024 3123 4567")
    email = models.EmailField("Email liên hệ", default="contact@techbuilding.vn")
    address = models.CharField("Trụ sở chính", max_length=255, default="Tòa nhà Đông Đô, Cầu Giấy, TP. Hà Nội")
    intro_video_url = models.URLField("Link TVC YouTube", blank=True, null=True)

    class Meta:
        verbose_name = "1. Cấu hình Website"
        verbose_name_plural = "1. Cấu hình Website"

    def __str__(self):
        return self.brand_name

class HeroSlide(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
        verbose_name="ID (UUID)"
    )
    title = models.CharField("Tiêu đề", max_length=200)
    bg_image = models.ImageField("Ảnh nền Banner", upload_to="banners/")
    is_active = models.BooleanField("Kích hoạt", default=True)
    created_at = models.DateTimeField("Ngày tạo", auto_now_add=True)
    updated_at = models.DateTimeField("Ngày cập nhật", auto_now=True)

    class Meta:
        ordering = ["-created_at"]  # Sắp xếp theo ngày tạo mới nhất
        verbose_name = "2. Hero Banner Slider"
        verbose_name_plural = "2. Hero Banner Slider"

    def __str__(self):
        return self.title

class AchievementStat(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
        verbose_name="ID (UUID)"
    )
    label = models.CharField("Tên chỉ số", max_length=100)
    number_value = models.CharField("Con số (VD: 50+, 100%)", max_length=50)
    sub_text = models.CharField("Chú thích dưới", max_length=150, blank=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ["order"]
        verbose_name = "3. Chỉ số Thành tựu"
        verbose_name_plural = "3. Chỉ số Thành tựu"

    def __str__(self):
        return f"{self.label}: {self.number_value}"

class PmisFeatureModule(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
        verbose_name="ID (UUID)"
    )
    name = models.CharField("Tên phân hệ / Tính năng", max_length=255)
    summary = RichTextField("Mô tả chức năng chi tiết", blank=True, null=True)
    is_featured = models.BooleanField("Hiển thị trang chủ", default=False)
    created_at = models.DateTimeField("Ngày tạo", auto_now_add=True)
    updated_at = models.DateTimeField("Ngày cập nhật", auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "4. Phân hệ Tính năng PMIS"
        verbose_name_plural = "4. Phân hệ Tính năng PMIS"

    def __str__(self):
        return f"{self.name}"