print("Kiosk Nhập liệu Nhân sự Số")

TOTAL_EMPLOYEES = 3

for i in range(1, TOTAL_EMPLOYEES + 1):
    print(f"Lượt nhập liệu thứ {i}/{TOTAL_EMPLOYEES}")

    employee_id = input("Nhập mã nhân viên: ").strip()
    full_name = input("Nhập họ và tên nhân viên: ").strip()
    department = input("Nhập phòng ban công tác: ").strip()
    
    if not employee_id or not full_name:
        print("\n[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.\n")
        continue
        
    print("\n" + "="*40)
    print("PHIẾU HỒ SƠ ĐIỆN TỬ")
    print("="*40)
    print(f" Mã nhân viên : {employee_id}")
    print(f" Họ và tên    : {full_name}")
    print(f" Phòng ban    : {department if department else 'Chưa cập nhật'}")
    print("="*40)
    print(" Hệ thống: Tiếp nhận hồ sơ thành công.\n")

print("Hệ thống hoàn thành tiếp nhận dữ liệu ngày hôm nay!")