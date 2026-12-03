"""Sinh mã xác thực theo bộ đếm cho thiết bị thanh toán MoMo tại cửa hàng (mô hình đơn giản hóa)."""


def otp_value_v1(seed, counter, mod):
    """Giá trị seed mũ counter rồi lấy phần dư khi chia cho mod (counter >= 0, mod >= 1).

    Ý tưởng: Đệ quy lũy thừa nhị phân (chia đôi số mũ mỗi bước, giữ % mod ở từng bước).
    Độ phức tạp: Thời gian O(log(counter)), bộ nhớ phụ O(log(counter)).
    """
    if mod == 1:
        return 0
    if counter == 0:
        return 1

    half = otp_value_v1(seed, counter // 2, mod)
    result = (half * half) % mod

    if counter % 2 == 1:
        result = (result * (seed % mod)) % mod

    return result


def otp_value_v2(seed, counter, mod):
    """Cùng kết quả với otp_value_v1, cài theo giải pháp thứ hai.

    Ý tưởng: Vòng lặp lũy thừa nhị phân (duyệt bit của counter, bình phương base và nhân khi bit = 1).
    Độ phức tạp: Thời gian O(log(counter)), bộ nhớ phụ O(1).
    """
    if mod == 1:
        return 0

    result = 1
    base = seed % mod
    exp = counter

    while exp > 0:
        if exp % 2 == 1:
            result = (result * base) % mod
        base = (base * base) % mod
        exp //= 2

    return result


def otp_message(seed, counter, mod):
    """Mã hiển thị 6 chữ số trên thiết bị, dùng giải pháp đã chọn.

    Ý tưởng: Kiểm tra hợp lệ đầu vào trước, sau đó dùng otp_value_v2 và định dạng đủ 6 chữ số.
    Độ phức tạp: Thời gian O(log(counter)), bộ nhớ phụ O(1).
    """
    if counter < 0:
        return "Bộ đếm không hợp lệ."
    if mod < 1 or mod > 1000000:
        return "Cấu hình thiết bị không hợp lệ."

    value = otp_value_v2(seed, counter, mod)
    return f"Mã xác thực lần {counter}: {value:06d}"


if __name__ == "__main__":
    print(otp_message(7, 3, 1000000))
    print(otp_message(123457, 10, 999983))
    print(otp_message(123457, 0, 999983))
    print(otp_message(5, 4, 1))
    print(otp_message(123457, -1, 999983))
    print(otp_message(123457, 5000, 999983))
    print(otp_message(123457, 1000000000, 999983))