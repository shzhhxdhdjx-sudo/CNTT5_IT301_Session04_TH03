"""Nghiệp vụ kiểm tra mã vận đơn tại bưu cục J&T Express.

Mã vận đơn gồm "JT" và 10 chữ số; chữ số cuối là chữ số kiểm tra theo thuật toán Luhn:
đi từ chữ số cuối sang trái, gấp đôi các chữ số ở vị trí thứ 2, 4, 6... (nếu được số lớn hơn 9 thì trừ 9), cộng tất cả;
mã đúng khi tổng chia hết cho 10. Các hàm xử lý chuỗi và list viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

SAMPLE_PARCELS = [["JT8402193752", "Nguyễn Hoài An"], ["JT5120064380", "Trần Bảo Ngọc"], ["JT7301182643", "Lê Quốc Huy"]]


def make_parcels():
    """Có sẵn. Trả về bản sao danh sách đơn đã nhận."""
    return [p[:] for p in SAMPLE_PARCELS]


def clean(text):
    """Bỏ mọi dấu cách và dấu gạch ngang, đổi chữ thường thành chữ hoa. Đệ quy, không vòng lặp, không replace().
    
    Trường hợp cơ sở: chuỗi rỗng -> ""
    Bước đệ quy: xử lý ký tự đầu + clean(phần còn lại)
    """
    if not text:  # Trường hợp cơ sở
        return ""
    first = text[0]
    rest = text[1:]
    # Xử lý ký tự đầu
    if first == ' ' or first == '-':
        processed = ""
    elif 'a' <= first <= 'z':
        processed = chr(ord(first) - 32)  # chuyển thành hoa
    else:
        processed = first
    return processed + clean(rest)


def luhn_sum(digits, double):
    """Tổng Luhn của chuỗi chữ số, xét từ chữ số cuối; double cho biết chữ số cuối có được gấp đôi không. Đệ quy, không vòng lặp.
    
    Trường hợp cơ sở: chuỗi rỗng -> 0
    Bước đệ quy: xử lý chữ số cuối (có gấp đôi nếu double=True), cộng với luhn_sum(phần còn lại, not double)
    """
    if not digits:  # Trường hợp cơ sở
        return 0
    # Xét từ cuối: tách chữ số cuối và phần còn lại
    last_digit = int(digits[-1])
    rest = digits[:-1]
    
    if double:
        val = last_digit * 2
        if val > 9:
            val -= 9
    else:
        val = last_digit
    
    return val + luhn_sum(rest, not double)


def check_digit(body):
    """Chữ số kiểm tra (0-9) cho 9 chữ số đầu body, để mã body + chữ số đó đúng theo Luhn.
    
    Tổng Luhn của body + check_digit phải chia hết cho 10.
    Gọi luhn_sum(body + '0', False) để tính tổng với chữ số kiểm tra giả định là 0,
    sau đó tìm chữ số cần thêm để tổng % 10 == 0.
    """
    # Tổng Luhn của body + '0' (chữ số cuối là 0, không gấp đôi vì vị trí lẻ từ phải sang)
    total = luhn_sum(body + "0", False)
    # Chữ số kiểm tra = (10 - total % 10) % 10
    return (10 - total % 10) % 10


def normalize(text):
    """Làm sạch mã; sai dạng báo ValueError("Mã vận đơn phải gồm JT và 10 chữ số"). Trả về mã đã làm sạch."""
    cleaned = clean(text)
    # Kiểm tra độ dài: phải đủ 12 ký tự (JT + 10 chữ số)
    if len(cleaned) != 12:
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")
    # Kiểm tra bắt đầu bằng JT
    if not cleaned.startswith("JT"):
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")
    # Kiểm tra 10 ký tự cuối đều là chữ số
    digits_part = cleaned[2:]
    if not digits_part.isdigit():
        raise ValueError("Mã vận đơn phải gồm JT và 10 chữ số")
    return cleaned


def is_valid(code):
    """Mã (đã làm sạch, đúng dạng) có đúng chữ số kiểm tra không."""
    digits = code[2:]  # 10 chữ số
    total = luhn_sum(digits, False)
    return total % 10 == 0


def invalid_codes(codes):
    """List các mã sai (sai dạng hoặc sai chữ số kiểm tra) trong list chuỗi codes, giữ thứ tự, viết như người dùng gõ
    nhưng đã bỏ khoảng trắng hai đầu. Đệ quy, không vòng lặp.
    
    Trường hợp cơ sở: list rỗng -> []
    Bước đệ quy: kiểm tra phần tử đầu, nếu sai thì thêm vào kết quả, đệ quy phần còn lại
    """
    if not codes:  # Trường hợp cơ sở
        return []
    first_raw = codes[0]
    first_stripped = first_raw.strip()
    rest = codes[1:]
    
    # Kiểm tra mã đầu
    try:
        normalized = normalize(first_stripped)
        valid = is_valid(normalized)
        if not valid:
            # Sai chữ số kiểm tra -> thêm mã đã strip
            return [first_stripped] + invalid_codes(rest)
    except ValueError:
        # Sai dạng -> thêm mã đã strip
        return [first_stripped] + invalid_codes(rest)
    
    # Hợp lệ -> không thêm, đệ quy tiếp
    return invalid_codes(rest)


def receive(parcels, code_text, name):
    """Nhận đơn mới vào cuối danh sách, trả về đơn. Lỗi (danh sách giữ nguyên): lỗi của normalize,
    "Mã vận đơn sai chữ số kiểm tra", "Mã <MÃ> đã được nhận", "Người nhận không được để trống"."""
    # Kiểm tra người nhận
    name_stripped = name.strip()
    if not name_stripped:
        raise ValueError("Người nhận không được để trống")
    
    # Chuẩn hóa mã
    normalized = normalize(code_text)
    
    # Kiểm tra chữ số kiểm tra
    if not is_valid(normalized):
        raise ValueError("Mã vận đơn sai chữ số kiểm tra")
    
    # Kiểm tra trùng
    for parcel in parcels:
        if parcel[0] == normalized:
            raise ValueError(f"Mã {normalized} đã được nhận")
    
    # Thêm đơn mới
    new_parcel = [normalized, name_stripped]
    parcels.append(new_parcel)
    return new_parcel
