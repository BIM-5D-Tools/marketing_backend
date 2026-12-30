# backend/apps/services/admin.py
from django.contrib import admin
from django.utils.safestring import mark_safe
from .models import BimServiceDetail, BimServiceGallery

class BimServiceGalleryInline(admin.TabularInline):
    model = BimServiceGallery
    extra = 3
    fields = ("stage_tag", "image", "created_at")
    readonly_fields = ("created_at",)  # <-- Thêm dòng này

@admin.register(BimServiceDetail)
class BimServiceDetailAdmin(admin.ModelAdmin):
    list_display = ("category", "title", "created_at", "is_active")
    readonly_fields = ("created_at",)  # <-- Thêm dòng này
    inlines = [BimServiceGalleryInline]

    fieldsets = (
        ("1. THÔNG TIN CHUNG", {
            "fields": ("category", "title", "short_summary", "video_url", "created_at", "is_active"),
            "classes": ("section-common",)
        }),
        ("2. DÀNH CHO BIM 3D (3 GIAI ĐOẠN)", {
            "fields": ("tkcs_desc", "tkbvtc_desc", "bvhc_desc"),
            "classes": ("section-bim-3d",)
        }),
        ("3. DÀNH CHO TRIỂN KHAI BẢN VẼ & TOOL XUNG ĐỘT", {
            "fields": ("clash_tool_url", "drawing_note"),
            "classes": ("section-drawing",)
        }),
        ("4. DÀNH CHO BIM 5D: KHỐI LƯỢNG", {
            "fields": (
                "image_tool_revit", "image_web_data",
                "material_db_5d", "revit_connect_desc", 
                "upload_revit_desc", "export_desc"
            ),
            "classes": ("section-bim-5d",)
        }),
        ("5. DÀNH CHO BIM 6D: VẬN HÀNH", {
            "fields": (
                "model_3d_snapshot", "app_snapshot", "panorama_image",
                "material_db_6d", "ifc_upload_desc", 
                "ifc_link_desc", "operation_app_desc"
            ),
            "classes": ("section-bim-6d",)
        }),
    )

    def changeform_view(self, request, object_id=None, form_url='', extra_context=None):
        extra_context = extra_context or {}
        # Nhúng trực tiếp script JS có logic selector chuẩn theo cấu trúc HTML thực tế của Django Admin
        js_code = """
        <script>
        (function() {
            function initToggle() {
                var select = document.getElementById('id_category');
                if (!select) return;

                function getFieldsets() {
                    var fieldsets = document.querySelectorAll('fieldset');
                    var map = {};
                    fieldsets.forEach(function(fs) {
                        var h2 = fs.querySelector('h2');
                        if (!h2) return;
                        var title = h2.textContent.trim();
                        if (title.indexOf('BIM 3D') !== -1) map['bim_3d'] = fs;
                        else if (title.indexOf('TRIỂN KHAI BẢN VẼ') !== -1) map['drawing'] = fs;
                        else if (title.indexOf('BIM 5D') !== -1) map['bim_5d'] = fs;
                        else if (title.indexOf('BIM 6D') !== -1) map['bim_6d'] = fs;
                    });
                    return map;
                }

                function applyToggle() {
                    var val = select.value;
                    var map = getFieldsets();
                    
                    // Ẩn tất cả các mục đặc thù
                    Object.keys(map).forEach(function(k) {
                        if (map[k]) map[k].style.display = 'none';
                    });

                    // Chỉ hiển thị mục khớp với giá trị đang chọn
                    if (map[val]) {
                        map[val].style.display = 'block';
                    }
                }

                // Chạy ngay khi tải xong
                applyToggle();
                select.addEventListener('change', applyToggle);
            }

            if (document.readyState === 'loading') {
                document.addEventListener('DOMContentLoaded', initToggle);
            } else {
                initToggle();
            }
        })();
        </script>
        """
        extra_context['admin_toggle_script'] = mark_safe(js_code)
        return super().changeform_view(request, object_id, form_url, extra_context)
