# Phân tích lỗi: cheapest / merge_sort_by (FUTA, chuyến rẻ nhất)

Mã cũ có **hai lỗi**: `merge_sort_by` dùng `<` khi trộn (mất tính ổn định), và `cheapest` không chặn `k <= 0` (lát cắt `ranked[:k]` với k âm không rỗng).

## 1. Cây chia trên sáu chuyến (theo giá) và các lần trộn của mã cũ

Giá: FT101 = 250, FT108 = 290, FT102 = 310, FT103 = 250, FT110 = 275, FT105 = 290.

```
                  [FT101 250, FT108 290, FT102 310, FT103 250, FT110 275, FT105 290]
                 /                                              \
   [FT101 250, FT108 290, FT102 310]                 [FT103 250, FT110 275, FT105 290]
        /                \                                 /                  \
   [FT101 250]    [FT108 290, FT102 310]            [FT103 250]      [FT110 275, FT105 290]
                    /            \                                      /           \
              [FT108 290]    [FT102 310]                          [FT110 275]   [FT105 290]
```
Các lần trộn (mã cũ, dấu `<`):

| Trộn | So sánh | Kết quả |
|---|---|---|
| FT108 và FT102 | 290 < 310 | FT108, FT102 |
| FT101 và (FT108, FT102) | 250 < 290 | FT101, FT108, FT102 |
| FT110 và FT105 | 275 < 290 | FT110, FT105 |
| FT103 và (FT110, FT105) | 250 < 275 | FT103, FT110, FT105 |
| (FT101, FT108, FT102) và (FT103, FT110, FT105) | xem mục 2 | FT103, FT101, FT110, FT105, FT108, FT102 |

## 2. Lần trộn nào đưa FT103 lên trước FT101

Lần trộn cuối. So `key(FT101) < key(FT103)` tức `250 < 250` là **sai**, nên rơi vào nhánh `else` lấy bên **phải** (FT103). Lần này quyết định lỗi. Tiếp đó: FT101 (250) so FT110 (275) lấy FT101; FT108 (290) so FT110 (275) lấy FT110; FT108 (290) so FT105 (290): `<` sai nên lấy bên phải FT105 trước FT108 (cùng giá nhưng FT108 sớm hơn). Kết quả mã cũ: `FT103, FT101, FT110, FT105, FT108, FT102`. Bốn dòng của khách khớp: hai chuyến rẻ nhất là `FT103, FT101`; `ranked[:-1]` là năm mã đầu.

## 3. Vì sao `<` làm mất tính ổn định

Tính ổn định: **các phần tử có khóa bằng nhau giữ nguyên thứ tự ban đầu của chúng**. Ở bước trộn, hai phần tử bằng khóa, một ở nửa trái (đứng trước trong list gốc), một ở nửa phải (đứng sau). Muốn giữ thứ tự thì khi bằng nhau phải lấy bên **trái** trước. Điều kiện `<` coi "bằng nhau" là không nhỏ hơn nên rơi vào nhánh lấy bên phải: đảo thứ tự. Điều kiện `<=` lấy bên trái khi bằng nhau, đúng.

## 4. Vì sao lỗi không lộ khi mọi chuyến khác giá

Khi không có hai khóa bằng nhau thì `<` và `<=` cho cùng kết quả ở mọi phép so sánh, nên thứ tự đúng. Lỗi chỉ xuất hiện ở các phép so sánh có hai khóa **bằng nhau**.

## 5. `ranked[:k]` với k âm

- `k = -1`: `ranked[:-1]` là mọi phần tử **trừ phần tử cuối**: với sáu chuyến ra năm chuyến (đúng như khách thấy).
- `k = 0`: `ranked[:0]` là list rỗng, tình cờ đúng.
- Sửa ở đầu `cheapest`: `if k <= 0: return []` trước khi xếp (cũng đỡ phải xếp khi không cần).

## 6. Nếu dùng `sorted(trips, key=lambda t: t[1])`

Vẫn giữ quy định cùng giá thì chuyến sớm trước, vì `sorted` của Python **ổn định** (được bảo đảm) và `trips` đã theo thứ tự giờ. (Đề cấm dùng ở bài này; mình chỉ dùng `sorted` trong test để đối chiếu.)

## 7. Độ phức tạp

- Thời gian `cheapest`: **O(n log n)** (Merge sort) cộng O(k) lấy k mã.
- Bộ nhớ phụ: **O(n)** (list mới ở mỗi mức trộn, tổng cùng lúc O(n); ngăn xếp đệ quy O(log n)).
- Khi k nhỏ (k = 3) và n lớn, chỉ cần k chuyến rẻ nhất nên không cần xếp cả list: duyệt một lần, giữ k chuyến rẻ nhất bằng một **heap** kích thước k (khóa `(giá, chỉ số)` để cùng giá thì chuyến sớm trước), tốn O(n log k) thời gian và O(k) bộ nhớ; hoặc chọn k phần tử nhỏ nhất bằng quickselect. (Chỉ là ý tưởng, không cài.)

## 8. Bốn bộ dữ liệu thử (có trong `test_chuyen_re_nhat.py`)

| # | Đầu vào | Mong đợi | Kết quả thật |
|---|---|---|---|
| 1 | sáu chuyến mẫu, `k = 0` | `[]` | `[]` (bản cũ cũng `[]`) |
| 2 | sáu chuyến mẫu, `k = 100` (lớn hơn số chuyến) | cả 6 mã theo giá, cùng giá sớm trước: `FT101, FT103, FT110, FT108, FT105, FT102` | giống mong đợi (bản cũ: `FT103, FT101, FT110, FT105, FT108, FT102`) |
| 3 | list rỗng, `k = 3` | `[]` | `[]` |
| 4 | ba chuyến cùng giá 100: A 05:00, B 06:00, C 07:00; `k = 3` | `[A, B, C]` | `[A, B, C]` (bản cũ đảo thứ tự) |

## 9. Kiểm tra

`python chuyen_re_nhat.py` in đúng 4 dòng của đề; `pytest -q`: 5 test xanh (do mình tự viết vì đề không kèm test; có kiểm tra ngẫu nhiên 200 list so với `sorted()` ổn định).
