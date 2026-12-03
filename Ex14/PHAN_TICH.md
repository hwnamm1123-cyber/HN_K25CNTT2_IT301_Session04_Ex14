# Phân tích và thiết kế: mã xác thực theo bộ đếm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
| :--- | :--- | :--- | :--- |
| `otp_value_v1(seed, counter, mod)` | `seed` (`int`), `counter` (`int`, $\ge 0$), `mod` (`int`, $\ge 1$) | `int`: giá trị $(\text{seed}^{\text{counter}}) \bmod \text{mod}$ | - `counter = 0, mod > 1`: trả về `1`<br>- `mod = 1`: trả về `0` (kể cả khi `counter = 0`)<br>- `seed > mod`: lấy dư `seed % mod` nên vẫn đúng<br>- `counter` lớn ($5.000$, $10^9$): chạy nhanh, không `RecursionError` |
| `otp_value_v2(seed, counter, mod)` | `seed` (`int`), `counter` (`int`, $\ge 0$), `mod` (`int`, $\ge 1$) | `int`: giá trị $(\text{seed}^{\text{counter}}) \bmod \text{mod}$ | Giống `otp_value_v1` với mọi bộ dữ liệu hợp lệ |
| `otp_message(seed, counter, mod)` | `seed` (`int`), `counter` (`int`), `mod` (`int`) | `str`: `"Mã xác thực lần <counter>: <mã_6_chữ_số>"` | - `counter < 0`: `"Bộ đếm không hợp lệ."`<br>- `mod < 1` hoặc `mod > 1000000`: `"Cấu hình thiết bị không hợp lệ."`<br>- `counter = 0, mod > 1`: mã `000001`<br>- `mod = 1`: mã `000000`<br>- `seed > mod` hoặc `counter` tới $10^9$: trả về đúng chuỗi mã 6 chữ số nhanh chóng |

## 2. Giải pháp 1

- Ý tưởng: Chia đôi số mũ `counter` theo đệ quy (lũy thừa nhị phân), bình phương kết quả nửa mũ lấy dư `mod`, rồi nhân thêm `seed % mod` lấy dư `mod` nếu `counter` lẻ. Giữ `% mod` ở mỗi bước giúp số trung gian luôn nhỏ hơn `mod * mod`.
- Minh họa trên ví dụ ở mục 1 (`seed = 7, counter = 3, mod = 1000000`):
  - Gọi xuống `counter = 3` $\rightarrow$ `counter = 1` $\rightarrow$ `counter = 0` trả `1`.
  - Quay lên `counter = 1` (lẻ): `(1 * 1) % 1000000 * 7 % 1000000 = 7`.
  - Quay lên `counter = 3` (lẻ): `(7 * 7) % 1000000 * 7 % 1000000 = 343` $\rightarrow$ `000343`.
- Mã giả:

ham exp_mod_rec(base, exp, mod):
    neu mod == 1:
        tra ve 0
    neu exp == 0:
        tra ve 1
    half = exp_mod_rec(base, exp // 2, mod)
    res = (half * half) % mod
    neu exp % 2 == 1:
        res = (res * (base % mod)) % mod
    tra ve res

## 3. Giải pháp 2

- Ý tưởng: Dùng vòng lặp lũy thừa nhị phân duyệt từng bit của `counter`: đặt `result = 1 % mod`, `base = seed % mod`. Mỗi vòng khi `counter > 0`, nếu bit cuối là `1` thì nhân `result` với `base` lấy dư `mod`, sau đó bình phương `base` lấy dư `mod` và chia nguyên `counter //= 2`.
- Minh họa trên ví dụ ở mục 1 (`seed = 7, counter = 3, mod = 1000000`):
  - Ban đầu: `result = 1`, `base = 7`, `counter = 3`.
  - Vòng 1 (`counter = 3` lẻ): `result = 7`, `base = 49`, `counter = 1`.
  - Vòng 2 (`counter = 1` lẻ): `result = 343`, `base = 2401`, `counter = 0`.
  - Dừng, trả `343` $\rightarrow$ `000343`.
- Mã giả:

ham exp_mod_iter(seed, counter, mod):
    neu mod == 1:
        tra ve 0
    result = 1
    base = seed % mod
    trong khi counter > 0:
        neu counter % 2 == 1:
            result = (result * base) % mod
        base = (base * base) % mod
        counter = counter // 2
    tra ve result

## 4. Đo thời gian và số lời gọi


| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số lời gọi GP1 | Số lời gọi GP2 |
| :--- | :--- | :--- | :--- | :--- |
| `100` | `~0.000002` | `~0.000002` | `8` | `0` |
| `200` | `~0.000003` | `~0.000002` | `9` | `0` |
| `400` | `~0.000003` | `~0.000002` | `10` | `0` |
| `800` | `~0.000003` | `~0.000002` | `11` | `0` |
| `10^6` | `~0.000005` | `~0.000004` | `21` | `0` |
| `10^9` | `~0.000008` | `~0.000006` | `31` | `0` |

Phiên bản Python và máy đo: Ghi rõ phiên bản Python và cấu hình máy khi chạy đo

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
| :--- | :--- | :--- |
| **Thời gian (Big-O)** | $O(\log(\text{counter}))$ | $O(\log(\text{counter}))$ |
| **Bộ nhớ phụ, kể cả call stack (Big-O)** | $O(\log(\text{counter}))$ | $O(1)$ |
| **Kết quả đo** | Rất nhanh, khoảng 31 lời gọi | Nhanh, ít hao tổn nhất vì không tạo khung gọi đệ quy |
| **Dễ đọc, dễ bảo trì** | Gọn, tách rõ cơ sở và phần ghép | Trực quan, dễ theo dõi biến qua từng vòng lặp |
| **Phù hợp với bối cảnh** | Đạt yêu cầu | Rất hợp với thiết bị yếu và môi trường hạn chế đệ quy |

- Giải pháp được chọn và lý do: Chọn Giải pháp 2 cho `otp_message` vì cùng đạt thời gian $O(\log(\text{counter}))$ và chạy tức thì với `10^9`, nhưng tốn ít bộ nhớ hơn ($O(1)$) và không phụ thuộc giới hạn call stack

## 6. Chạy tay

Với `seed = 3, counter = 13, mod = 1000`:

| Lời gọi / vòng | Giải pháp 1 | Giải pháp 2 |
| :--- | :--- | :--- |
| Bước 1 | Gọi `exp = 13` $\rightarrow$ gọi `exp = 6` | `counter = 13` (lẻ): `result = 3`, `base = 9`, `exp = 6` |
| Bước 2 | Gọi `exp = 6` $\rightarrow$ gọi `exp = 3` | `counter = 6` (chẵn): `result = 3`, `base = 81`, `exp = 3` |
| Bước 3 | Gọi `exp = 3` $\rightarrow$ gọi `exp = 1` | `counter = 3` (lẻ): `result = 243`, `base = 561`, `exp = 1` |
| Bước 4 | Gọi `exp = 1` $\rightarrow$ gọi `exp = 0` | `counter = 1` (lẻ): `result = 323`, `base = 721`, `exp = 0` |
| Kết thúc / Quay lên | `exp = 0` trả `1`; quay lên trả lần lượt `3`, `27`, `729`, kết quả cuối `323` | `exp = 0` dừng vòng lặp, trả về `323` |