import uuid
from django.db import models

class Contact(models.Model):
    SERVICE_CHOICES = [
        ("bim_consulting", "Tư vấn BIM & Chuyển đổi số"),
        ("drawing_design", "Triển khai bản vẽ & Thiết kế"),
        ("pmis_software", "Triển khai Hệ thống PMIS"),
        ("other", "Khác"),
    ]
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
        verbose_name="ID (UUID)"
    )
    name = models.CharField("Họ và tên", max_length=150)
    email = models.EmailField("Email liên hệ")
    phone = models.CharField("Số điện thoại", max_length=30)
    company = models.CharField("Tên công ty", max_length=200, blank=True)
    service_interest = models.CharField("Dịch vụ quan tâm", max_length=50, choices=SERVICE_CHOICES, default="bim_consulting")
    message = models.TextField("Nội dung lời nhắn")
    is_processed = models.BooleanField("Đã xử lý", default=False)
    created_at = models.DateTimeField("Ngày gửi", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Yêu cầu Liên hệ & Tư vấn"
        verbose_name_plural = "Yêu cầu Liên hệ & Tư vấn"

    def __str__(self):
        return f"{self.name} - {self.phone}"