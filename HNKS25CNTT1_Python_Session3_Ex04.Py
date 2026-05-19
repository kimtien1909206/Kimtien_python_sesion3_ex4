print("--- HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI ---")
while True:
    count = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))
    if count <= 0:
        print("[LỖI] Số lượng không hợp lệ! Vui lòng nhập một con số lớn hơn 0.")
    else:
        print(f"[THÀNH CÔNG] Đã ghi nhận yêu cầu cấp phát tài sản cho {count} nhân sự mới!")
        break
print("--- CHƯƠNG TRÌNH KẾT THÚC ---")