import sys
print("=== HỆ THỐNG SÀNG LỌC ĐIỀU KIỆN PHẪU THUẬT ===")
try:
    age = int(input("Nhập tuổi bệnh nhân: "))
    systolic_bp = int(input("Nhập huyết áp tâm thu (mmHg): "))
    blood_sugar = int(input("Nhập chỉ số đường huyết (mg/dL): "))
except ValueError:
    print("Dữ liệu nhập vào không hợp lệ")
    sys.exit()
if age < 0 or systolic_bp < 0 or blood_sugar < 0:
    print("Dữ liệu nhập vào không hợp lệ")
    sys.exit()
print("\n--- KẾT QUẢ SÀNG LỌC TIỀN PHẪU ---")

if age < 75:
    if 90 <= systolic_bp <= 140:
        if blood_sugar < 150:
            print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
        else:
            print("TỪ CHỐI PHẪU THUẬT")
            print(f" Lý do: Đường huyết cao vượt mức cho phép ({blood_sugar} mg/dL >= 150 mg/dL).")
    else:
        print("TỪ CHỐI PHẪU THUẬT")
        print(f" Lý do: Huyết áp tâm thu không nằm trong giới hạn an toàn 90-140 mmHg (Hiện tại: {systolic_bp} mmHg).")
else:
    print("TỪ CHỐI PHẪU THUẬT")
    print(f" Lý do: Bệnh nhân vượt quá giới hạn tuổi phẫu thuật an toàn ({age} tuổi >= 75 tuổi).")