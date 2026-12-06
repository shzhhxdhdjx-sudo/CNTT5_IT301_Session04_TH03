"""Chương trình menu dòng lệnh kiểm tra mã vận đơn J&T Express. Chạy: python main.py"""
from van_don import make_parcels, normalize, is_valid, check_digit, invalid_codes, receive


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== J&T EXPRESS - BƯU CỤC THỦ ĐỨC =====")
    print("1. Kiểm tra mã vận đơn")
    print("2. Nhận đơn")
    print("3. Kiểm tra lô mã của đối tác")
    print("4. Xem đơn đã nhận")
    print("5. Thoát")


def check_menu():
    """Chức năng 1, menu phụ: 1 kiểm tra một mã; 2 tính chữ số kiểm tra cho 9 chữ số đầu."""
    print("1. Kiểm tra một mã  2. Tính chữ số kiểm tra")
    choice = input("Chọn: ").strip()
    
    if choice == "1":
        # Kiểm tra một mã
        code_input = input("Mã vận đơn: ").strip()
        try:
            normalized = normalize(code_input)
            if is_valid(normalized):
                print(f"Mã {normalized} hợp lệ.")
            else:
                print(f"Mã {normalized} sai chữ số kiểm tra.")
        except ValueError as e:
            print(f"Lỗi: {e}")
    elif choice == "2":
        # Tính chữ số kiểm tra cho 9 chữ số đầu
        body_input = input("9 chữ số đầu: ").strip()
        if len(body_input) != 9 or not body_input.isdigit():
            print("Lỗi: Cần đúng 9 chữ số")
            return
        check = check_digit(body_input)
        full_code = "JT" + body_input + str(check)
        print(f"Mã đầy đủ: {full_code}")
    else:
        print("Lựa chọn không hợp lệ.")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    parcels = make_parcels()
    
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == "1":
            check_menu()
        elif choice == "2":
            # Nhận đơn
            code_input = input("Mã vận đơn: ").strip()
            name_input = input("Người nhận: ").strip()
            try:
                new_parcel = receive(parcels, code_input, name_input)
                print(f"Đã nhận {new_parcel[0]} cho {new_parcel[1]}. Có {len(parcels)} đơn.")
            except ValueError as e:
                print(f"Lỗi: {e}")
        elif choice == "3":
            # Kiểm tra lô mã của đối tác
            codes_input = input("Lô mã (cách nhau bởi dấu phẩy): ").strip()
            if not codes_input:
                codes_list = []
            else:
                codes_list = codes_input.split(",")
            invalid = invalid_codes(codes_list)
            total = len(codes_list)
            valid_count = total - len(invalid)
            print(f"Hợp lệ {valid_count}/{total} mã.")
            if invalid:
                print(f"Mã sai: {', '.join(invalid)}")
        elif choice == "4":
            # Xem đơn đã nhận
            if not parcels:
                print("Chưa có đơn nào.")
            else:
                for i, parcel in enumerate(parcels, 1):
                    print(f"{i}. {parcel[0]} | {parcel[1]}")
        elif choice == "5":
            # Thoát
            print("Đã đóng ca nhận hàng. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
