print("-------KIOSK NHẬP LIỆU NHÂN SỰ SỐ---------")
for i in range (3) :
    print(f"----------Nhân viên thứ {i+1}----------")
    id = input("Mời bạn nhập mã nhân viên:")
    name = input("Mời bạn nhập tên: ")
    room = input("Mời bạn nhập phòng công tác: ")
    print("----------------------------------------")

    if id.strip() == "" or name.strip() == "":
        print("[CẢNH BÁO] Dữ liệu tên hoặc mã không hợp lệ! Hủy bỏ tạo hồ sơ cho nhân viên này.")
    else:
        print("==========THÔNG TIN==========")
        print(f"Mã nhân viên: {id} ")
        print(f"Họ và tên nhân viên: {name}")
        print(f"Phòng ban công tác: {room}")
        print("=============================")
print(" ĐÃ NHẬP THÀNH CÔNG !")
