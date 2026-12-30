# backend/apps/services/models.py
import os
import uuid
from django.db import models
from ckeditor.fields import RichTextField

def bim_asset_path(instance, filename):
    return os.path.join("services", filename)

def drawing_upload_path(instance, filename):
    return os.path.join("services", "drawings", filename)

def bim_asset_upload_path(instance, filename):
    return os.path.join("services", "bim_assets", filename)

def upload_service_file(instance, filename):
    return f"services/{instance.slug}/{filename}"

class BimServiceDetail(models.Model):
    CATEGORY_CHOICES = [
        ("bim_3d", "BIM 3D"),
        ("drawing", "Triển khai bản vẽ"),
        ("bim_4d", "BIM 4D"),
        ("bim_5d", "BIM 5D: Khối lượng"),
        ("bim_6d", "BIM 6D: Vận hành"),
    ]
    
    # --- THÔNG TIN CHUNG ---
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
        verbose_name="ID (UUID)"
    )
    category = models.CharField("Loại Dịch Vụ", max_length=50, choices=CATEGORY_CHOICES, unique=True)
    title = models.CharField("Tiêu đề trang", max_length=200, help_text="VD: Mô hình hóa BIM 3D, Bản vẽ & Trao đổi thiết kế...")
    short_summary = models.TextField("Mô tả tóm tắt ngắn", blank=True)
    video_url = models.URLField("Clip giới thiệu nhanh (YouTube/MP4)", blank=True, null=True)
    order = models.PositiveIntegerField("Thứ tự sắp xếp", default=0)
    is_active = models.BooleanField("Kích hoạt hiển thị", default=True)
    created_at = models.DateTimeField("Ngày tạo", auto_now_add=True)
    updated_at = models.DateTimeField("Ngày cập nhật", auto_now=True)

    # --- DÀNH RIÊNG CHO BIM 3D (Ảnh 2: 3 Giai đoạn TKCS - TKBVTC - BVHC) ---
    tkcs_desc = RichTextField("Nội dung BIM TKCS", blank=True, null=True)
    tkbvtc_desc = RichTextField("Nội dung BIM TKBVTC", blank=True, null=True)
    bvhc_desc = RichTextField("Nội dung BIM BVHC", blank=True, null=True)

    # --- DÀNH RIÊNG CHO TRIỂN KHAI BẢN VẼ (Ảnh 3) ---
    clash_tool_url = models.URLField("Link Web App Quản lý Xung đột", blank=True, null=True, default="https://bim-clash.techbuilding.vn")
    drawing_note = RichTextField("Ghi chú lưu trữ & phát hành bản vẽ", blank=True, null=True)

    # --- DÀNH RIÊNG CHO BIM 5D: KHỐI LƯỢNG (Ảnh 4) ---
    material_db_5d = RichTextField("5D - Về CSDL Vật tư / Công việc", blank=True, null=True)
    revit_connect_desc = RichTextField("5D - Về Tool BIM 5D Connect với Revit", blank=True, null=True)
    upload_revit_desc = RichTextField("5D - Upload KL lên Revit từ Web", blank=True, null=True)
    export_desc = RichTextField("5D - Khối lượng Export", blank=True, null=True)
    image_tool_revit = models.ImageField("Ảnh Tool Revit Add-in", upload_to=bim_asset_path, blank=True, null=True)
    image_web_data = models.ImageField("Ảnh CSDL Web TechBuilder", upload_to=bim_asset_path, blank=True, null=True)

    # --- DÀNH RIÊNG CHO BIM 6D: VẬN HÀNH (Ảnh 5) ---
    material_db_6d = RichTextField("6D - Về CSDL Vật tư / Công việc", blank=True, null=True)
    ifc_upload_desc = RichTextField("6D - Về Upload IFC", blank=True, null=True)
    ifc_link_desc = RichTextField("6D - Liên kết dữ liệu vào IFC", blank=True, null=True)
    operation_app_desc = RichTextField("6D - Ứng dụng vận hành", blank=True, null=True)
    panorama_image = models.ImageField("Ảnh 360 độ hiện trường", upload_to=bim_asset_path, blank=True, null=True)
    model_3d_snapshot = models.ImageField("Ảnh mô hình IFC vận hành", upload_to=bim_asset_path, blank=True, null=True)
    app_snapshot = models.ImageField("Ảnh giao diện Web vận hành", upload_to=bim_asset_path, blank=True, null=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Quản lý Dịch vụ BIM"
        verbose_name_plural = "Quản lý Dịch vụ BIM"

    def __str__(self):
        return f"[{self.get_category_display()}] {self.title}"


# Gallery đính kèm ảnh (Dùng cho ảnh mô hình BIM 3D hoặc các trang bản vẽ lật trang)
class BimServiceGallery(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
        verbose_name="ID (UUID)"
    )
    service = models.ForeignKey(BimServiceDetail, related_name="gallery_items", on_delete=models.CASCADE)
    stage_tag = models.CharField(
        "Giai đoạn (Nếu là BIM 3D) hoặc Tên bản vẽ", 
        max_length=50, 
        blank=True, 
        help_text="Điền: TKCS, TKBVTC, BVHC hoặc Tên bản vẽ lật trang"
    )
    image = models.ImageField("File Ảnh", upload_to=bim_asset_path)
    created_at = models.DateTimeField("Ngày tạo", auto_now_add=True)
    updated_at = models.DateTimeField("Ngày cập nhật", auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Ảnh/Trang đính kèm"
        verbose_name_plural = "Bộ sưu tập Ảnh/Bản vẽ đính kèm"