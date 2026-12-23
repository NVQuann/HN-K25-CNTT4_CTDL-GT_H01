# BÀI LÀM PHA 1 – HACKATHON 01

- **Mã đề:** 08
- **Họ tên:** Nguyễn Văn Quân
- **Lớp:** CNTT4
- **Link repository:** https://github.com/NVQuann/HN-K25-CNTT4_CTDL-GT_H01
- **Hệ điều hành (Windows/macOS):** Windows
- **Phiên bản Python (gõ `python --version`):** Python 3.14.5

## 4.1. Phân tích độ phức tạp

| Hàm          | Độ phức tạp thời gian (xấu nhất) | Lý do (một câu)                                                     |
| ------------ | -------------------------------- | ------------------------------------------------------------------- |
| tim_don_giat | O(n)                             | Duyệt danh sách lần lượt để tìm mã đơn giặt                         |
| loc_trung    | O(n²)                            | Mỗi mã đơn phải kiểm tra trong danh sách kết quả để phát hiện trùng |
| goi_het      | O(n²)                            | Mỗi lần pop(0) phải dịch chuyển các phần tử còn lại                 |

## 4.2. Hàng đơn giặt chờ giặt

> Chấm trực tiếp trên file cleanpro/hang_doi.py. Đánh dấu `[x]` vào các mục đã làm để tự kiểm tra.

- [x] enqueue
- [x] dequeue (gồm trường hợp hàng rỗng và lấy phần tử cuối cùng)
- [x] size

## 4.3. Lịch nhận đồ có nút Hoàn tác

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [x] huy_nhan
- [x] hoan_tac

## 4.4. Nút Làm lại

> Chấm trực tiếp trên file cleanpro/lich_nhan.py.

- [x] hoan_tac đẩy thao tác vào \_lam_lai
- [x] lam_lai
- [x] dat_nhan, huy_nhan xoá hết các thao tác chờ làm lại

## 4.5. Đệ quy

> Mục a và phần sửa hàm ở mục b chấm trực tiếp trên file cleanpro/de_quy.py.

### b) Mã làm hàm la_doi_xung lỗi

```text
def la_doi_xung(ma):
    if len(ma) == 1:
        return True
    if ma[0] != ma[-1]:
        return False
    return la_doi_xung(ma[1:-1])

```

### b) Tên lỗi Python báo

```text
IndexError: string index out of range
```

### b) Nguyên nhân

Hàm không xử lý trường hợp chuỗi rỗng. Khi chuỗi có độ dài chẵn và các ký tự đối xứng giống nhau, hàm tiếp tục gọi đệ quy với chuỗi rỗng nhưng không có điều kiện dừng, dẫn đến lỗi vượt quá giới hạn đệ quy
