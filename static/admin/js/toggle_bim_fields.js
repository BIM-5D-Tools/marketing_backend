// backend/static/admin/js/toggle_bim_fields.js
document.addEventListener('DOMContentLoaded', function () {
    const categorySelect = document.getElementById('id_category');
    if (!categorySelect) return;

    function toggleFields() {
        const val = categorySelect.value;

        const sec3D = document.querySelector('.section-bim-3d');
        const secDrawing = document.querySelector('.section-drawing');
        const sec5D = document.querySelector('.section-bim-5d');
        const sec6D = document.querySelector('.section-bim-6d');

        // Mặc định ẩn toàn bộ các section chuyên biệt
        if (sec3D) sec3D.style.display = 'none';
        if (secDrawing) secDrawing.style.display = 'none';
        if (sec5D) sec5D.style.display = 'none';
        if (sec6D) sec6D.style.display = 'none';

        // Bật section tương ứng theo category được chọn
        if (val === 'bim_3d' && sec3D) {
            sec3D.style.display = 'block';
        } else if (val === 'drawing' && secDrawing) {
            secDrawing.style.display = 'block';
        } else if (val === 'bim_5d' && sec5D) {
            sec5D.style.display = 'block';
        } else if (val === 'bim_6d' && sec6D) {
            sec6D.style.display = 'block';
        }
    }

    // Chạy khi tải trang và khi người dùng thay đổi lựa chọn trong dropdown
    toggleFields();
    categorySelect.addEventListener('change', toggleFields);
});