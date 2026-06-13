from storage.disk_manager import calculate_disk_blocks
from storage.io_helper import safe_create_dir
from analytics.time_validator import parse_and_inspect_date

raw_files = [
    {"filename": "pod_ep1.mp3", "size_bytes": 4500, "duration_sec": 180, "upload_at": "2026-06-10"},
    {"filename": "movie_trailer.mp4", "size_bytes": 105000, "duration_sec": 145, "upload_at": "2026-06-31"},
    {"filename": "clip_short.mp4", "size_bytes": 8200, "duration_sec": 15, "upload_at": "2026-05-15"}
]

print("======== HỆ THỐNG QUẢN LÝ LƯU TRỮ RIKKEI MEDIA ======")

safe_create_dir("media_vault")
print("[SYSTEM] Kiểm tra hạ tầng lưu trữ... Hoàn tất.")

print("---------------------------------------------------------------------------")

success_count = 0

for file in raw_files:
    print(f"[TỆP TIN: {file['filename']}]")

    upload_date = parse_and_inspect_date(file["upload_at"])

    if upload_date is None:
        print(f" + Trạng thái phân loại: 🔴 THẤT BẠI (Lỗi: Định dạng ngày upload '{file['upload_at']}' không tồn tại)")
        print()
        continue

    blocks = calculate_disk_blocks(file["size_bytes"])

    # phân loại file
    if file["filename"].endswith(".mp3"):
        folder_type = "audio"
    else:
        folder_type = "video"

    print(f" + Dung lượng thực tế: {file['size_bytes']:,} Bytes")
    print(f" + Số khối phân vùng (4KB Block): {blocks} Blocks")
    print(f" + Trạng thái phân loại: 🟢 HỢP LỆ (Lưu trữ vào thư mục '{folder_type}')")

    success_count += 1
    print()

print("========================================================")
print(f"TIẾN ĐỘ QUÉT: Hoàn thành xử lý {success_count}/{len(raw_files)} tệp tin thành công. Hệ thống ổn định.")