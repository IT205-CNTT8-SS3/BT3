for i in range(3):
    id_employee = input("Nhập mã nhân viên: ")
    name_employee = input("Nhập Họ và tên nhân viên: ")
    department = input("Nhập phòng ban công tác: ")

    if not id_employee.strip() or not name_employee.strip():
        print("[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.")
        continue
    print("--------------------------------------------------")
    print("         PHIẾU HỒ SƠ NHÂN SỰ ĐIỆN TỬ              ")
    print("Mã nhân viên: ", id_employee)
    print("Họ và tên: ", name_employee)
    print("Phòng ban: ", department)
    print("--------------------------------------------------")
    print("Hồ sơ nhân sự đã được tạo thành công!")

print("Đã hoàn thành tạo hồ sơ cho 3 nhân viên.")