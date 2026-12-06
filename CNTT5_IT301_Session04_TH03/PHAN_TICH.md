# Phân tích và thiết kế: mã vận đơn J&T

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Kiểm tra mã vận đơn** (menu phụ) | | | |
| 1.1 Kiểm tra một mã | Mã gõ từ bàn phím (chuỗi) | `Mã JT8402193752 hợp lệ.` | Sai dạng: `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`<br>Sai chữ số kiểm tra: `Mã JT8402193753 sai chữ số kiểm tra.` |
| 1.2 Tính chữ số kiểm tra | 9 chữ số đầu (chuỗi) | `Mã đầy đủ: JT2604559019` | Không đúng 9 chữ số: `Lỗi: Cần đúng 9 chữ số` |
| **2. Nhận đơn** | Mã (chuỗi), Người nhận (chuỗi) | `Đã nhận JT2604559019 cho Phạm Minh Thư. Có 4 đơn.` | Sai mã: `Lỗi: Mã vận đơn phải gồm JT và 10 chữ số`<br>Sai chữ số kiểm tra: `Lỗi: Mã vận đơn sai chữ số kiểm tra`<br>Trùng mã: `Lỗi: Mã JT8402193752 đã được nhận`<br>Rỗng người nhận: `Lỗi: Người nhận không được để trống` |
| **3. Kiểm tra lô mã của đối tác** | Chuỗi mã cách nhau bởi dấu phẩy | `Hợp lệ 2/4 mã.`<br>`Mã sai: JT12345, JT9999999990` | Lô rỗng: `Hợp lệ 0/0 mã.` (không in dòng Mã sai) |
| **4. Xem đơn đã nhận** | Không có input | Danh sách: `1. JT8402193752 | Nguyễn Hoài An`<br>`2. JT5120064380 | Trần Bảo Ngọc`<br>... | Rỗng: `Chưa có đơn nào.` |
| **5. Thoát** | Không có input | `Đã đóng ca nhận hàng. Tạm biệt!` | - |
| **Menu chính** | Số 1-5 (chuỗi) | Chuyển đến chức năng tương ứng | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |
| **Menu phụ** | Số 1-2 (chuỗi) | Chuyển đến thao tác tương ứng | `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

**Mã giả (Pseudocode):**

```
KHỞI TẠO: parcels = make_parcels()  // 3 đơn mẫu

LẶP VÔ TẬN:
    HIỂN THỊ menu chính
    ĐỌC choice từ bàn phím
    
    NẾU choice == "1":
        // Menu phụ: Kiểm tra mã vận đơn
        IN "1. Kiểm tra một mã  2. Tính chữ số kiểm tra"
        ĐỌC sub_choice
        NẾU sub_choice == "1":
            ĐỌC code_input
            THỬ:
                normalized = normalize(code_input)
                NẾU is_valid(normalized): IN "Mã <normalized> hợp lệ."
                NGƯỢC LẠI: IN "Mã <normalized> sai chữ số kiểm tra."
            BẮT ValueError e: IN "Lỗi: <e>"
        NGƯỢC LẠI NẾU sub_choice == "2":
            ĐỌC body_input
            NẾU body_input không phải 9 chữ số: IN "Lỗi: Cần đúng 9 chữ số"
            NGƯỢC LẠI:
                check = check_digit(body_input)
                IN "Mã đầy đủ: JT<body_input><check>"
        NGƯỢC LẠI:
            IN "Lựa chọn không hợp lệ."
    
    NGƯỢC LẠI NẾU choice == "2":
        // Nhận đơn
        ĐỌC code_input, name_input
        THỬ:
            new_parcel = receive(parcels, code_input, name_input)
            IN "Đã nhận <new_parcel[0]> cho <new_parcel[1]>. Có <len(parcels)> đơn."
        BẮT ValueError e: IN "Lỗi: <e>"
    
    NGƯỢC LẠI NẾU choice == "3":
        // Kiểm tra lô mã
        ĐỌC codes_input
        codes_list = split(codes_input, ",") nếu không rỗng thì [] ngược lại
        invalid = invalid_codes(codes_list)
        valid_count = len(codes_list) - len(invalid)
        IN "Hợp lệ <valid_count>/<len(codes_list)> mã."
        NẾU invalid không rỗng: IN "Mã sai: <join(invalid, ', ')>"
    
    NGƯỢC LẠI NẾU choice == "4":
        // Xem đơn đã nhận
        NẾU parcels rỗng: IN "Chưa có đơn nào."
        NGƯỢC LẠI: IN từng đơn theo format "<stt>. <mã> | <người nhận>"
    
    NGƯỢC LẠI NẾU choice == "5":
        IN "Đã đóng ca nhận hàng. Tạm biệt!"
        THOÁT CHƯƠNG TRÌNH
    
    NGƯỢC LẠI:
        IN "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
```

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| **clean(text)** | `text == ""` → `""` | `process(text[0]) + clean(text[1:])`<br>• `' '` hoặc `'-'` → `""`<br>• `'a'..'z'` → `chr(ord(c)-32)`<br>• khác → giữ nguyên | Mỗi lần gọi đệ quy chuỗi ngắn đi 1 ký tự (`text[1:]`), chắc chắn về `""` sau n bước |
| **luhn_sum(digits, double)** | `digits == ""` → `0` | Xử lý `digits[-1]` (có gấp đôi nếu `double`), cộng với `luhn_sum(digits[:-1], not double)` | Mỗi lần gọi đệ quy chuỗi ngắn đi 1 ký tự (`digits[:-1]`), chắc chắn về `""` |
| **invalid_codes(codes)** | `codes == []` → `[]` | Kiểm tra `codes[0].strip()`: nếu sai dạng/sai checksum thì `[stripped] + invalid_codes(codes[1:])` ngược lại `invalid_codes(codes[1:])` | Mỗi lần gọi đệ quy list ngắn đi 1 phần tử (`codes[1:]`), chắc chắn về `[]` |

**Chạy tay `luhn_sum("8402193752", False)`:**

| Tầng | Digits đầu vào | Chữ số cuối | Gấp đôi? | Giá trị cộng | Digits còn lại | double lần sau |
|---|---|---|---|---|---|---|
| 1 | "8402193752" | 2 | Không | 2 | "840219375" | True |
| 2 | "840219375" | 5 | Có (5×2=10→1) | 1 | "84021937" | False |
| 3 | "84021937" | 7 | Không | 7 | "8402193" | True |
| 4 | "8402193" | 3 | Có (3×2=6) | 6 | "840219" | False |
| 5 | "840219" | 9 | Không | 9 | "84021" | True |
| 6 | "84021" | 1 | Có (1×2=2) | 2 | "8402" | False |
| 7 | "8402" | 2 | Không | 2 | "840" | True |
| 8 | "840" | 0 | Có (0×2=0) | 0 | "84" | False |
| 9 | "84" | 4 | Không | 4 | "8" | True |
| 10 | "8" | 8 | Có (8×2=16→7) | 7 | "" | False |
| 11 | "" | - | - | 0 (cơ sở) | - | - |

**Tổng = 2+1+7+6+9+2+2+0+4+7 = 40** → Chia hết cho 10 → Mã hợp lệ ✓

## 4. Chi phí chép chuỗi khi cắt text[1:]

Mỗi lần gọi `text[1:]` tạo chuỗi mới bằng cách chép `n-1` ký tự (với n là độ dài chuỗi hiện tại).

Với chuỗi đầu vào n ký tự, đệ quy gọi `n+1` lần (từ n về 0):
- Lần 1: chép n-1 ký tự
- Lần 2: chép n-2 ký tự
- ...
- Lần n: chép 0 ký tự

**Tổng ký tự chép = (n-1) + (n-2) + ... + 1 + 0 = n(n-1)/2 = O(n²)**

**Big-O: O(n²)** về thời gian và bộ nhớ do việc tạo chuỗi mới ở mỗi bước đệ quy.

*Lưu ý: Python strings là immutable, nên slicing luôn tạo bản sao. Để tối ưu có thể dùng index thay vì slicing, nhưng đề bài yêu cầu dùng `text[1:]` để tập trung vào tư duy đệ quy.*
