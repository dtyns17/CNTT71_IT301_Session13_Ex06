# PHAN TICH BAI TAP - IT301 SESSION 13 EX06
## Lam sach ma khuyen mai

## 1. Muc tieu

Bai toan yeu cau lam sach danh sach ma khuyen mai va tim cac ma moi chua ton tai trong danh sach cu.

Cac yeu cau chinh:

- Xoa khoang trang o dau va cuoi ma bang `strip()`.
- Chuyen ma ve chu hoa bang `upper()`.
- Loai bo ma rong.
- Loai bo ma trung, khong phan biet chu hoa va chu thuong.
- Giu thu tu xuat hien dau tien.
- Tim ma moi bang cau truc du lieu phu hop de toi uu toc do tra cuu.

## 2. Phan tich loi cua phien ban cu

Phien ban cu:

```python
def clean_codes(codes):
    return list(set(code.strip() for code in codes))


def new_codes(existing, incoming):
    old = clean_codes(existing)
    return [code for code in clean_codes(incoming) if code not in old]
```

### Loi 1: Dung set roi chuyen truc tiep thanh list

Set khong dam bao thu tu phan tu theo thu tu dau vao. Vi vay, `list(set(...))` co the lam thay doi thu tu ma khuyen mai.

Python su dung ham bam de ho tro luu tru va tra cuu trong set. Hash randomization co the lam gia tri bam cua chuoi khac nhau giua cac tien trinh Python. Tuy nhien, khong the ket luan rang moi lan chay deu chac chan cho ra mot thu tu khac.

### Loi 2: Khong chuan hoa chu hoa

Phien ban cu chi goi `strip()`, khong goi `upper()`. Vi vay, `GIAM20`, `Giam20` va `giam20` co the bi xem la cac ma khac nhau.

### Loi 3: Khong loai ma rong

Chuoi chi chua khoang trang sau khi goi `strip()` se tro thanh chuoi rong `""`. Phien ban cu khong kiem tra truong hop nay.

### Loi 4: Tra cuu tren list trong new_codes

Bieu thuc `code not in old` neu `old` la list co the phai duyet qua nhieu phan tu. Khi co nhieu ma can kiem tra, thoi gian se tang nhanh.

## 3. Chay tay voi du lieu mau

Du lieu:

```python
batch = [
    "XANH50", " xanhtet ", "GIAM20", "", "XANH50",
    "Giam20 ", "SANBAY", "   "
]
```

Qua trinh xu ly:

| Dau vao | Sau strip().upper() | Xu ly |
|---|---|---|
| XANH50 | XANH50 | Them |
| xanhtet | XANHTET | Them |
| GIAM20 | GIAM20 | Them |
| Chuoi rong | Chuoi rong | Bo qua |
| XANH50 | XANH50 | Bo qua vi trung |
| Giam20 | GIAM20 | Bo qua vi trung |
| SANBAY | SANBAY | Them |
| Khoang trang | Chuoi rong | Bo qua |

Ket qua:

```python
["XANH50", "XANHTET", "GIAM20", "SANBAY"]
```

## 4. Thiet ke thuat toan clean_codes

Su dung hai cau truc du lieu:

- `seen`: set de kiem tra ma da xuat hien.
- `result`: list de luu ket qua theo dung thu tu dau tien.

Cac buoc:

1. Tao set rong `seen` va list rong `result`.
2. Duyet tung ma trong danh sach.
3. Goi `strip().upper()` de chuan hoa.
4. Neu ma rong thi bo qua.
5. Neu ma chua co trong `seen`, them vao `seen` va `result`.
6. Tra ve `result`.

Set giup kiem tra trung lap nhanh, con list giup bao toan thu tu.

## 5. Thiet ke thuat toan new_codes

Cac buoc:

1. Goi `clean_codes(existing)` de chuan hoa danh sach cu.
2. Chuyen ket qua thanh set `existing_set`.
3. Goi `clean_codes(incoming)` de chuan hoa va loai trung danh sach moi.
4. Duyet danh sach moi; chi them ma khong co trong `existing_set`.
5. Tra ve danh sach ket qua.

Viec lam sach ca hai danh sach giup ham hoat dong dung ngay ca khi dau vao co khoang trang, chu thuong hoac ma lap.

## 6. Phan tich do phuc tap

Quy uoc:

- m: so phan tu trong danh sach ma cu.
- n: so phan tu trong danh sach ma moi.

### Phien ban cu

Danh sach `old` co toi da m phan tu. Moi lan kiem tra `code not in old` co the ton toi O(m). Lap lai voi n ma moi:

```text
O(n * m)
```

### Phien ban moi

- Lam sach danh sach cu: O(m) trung binh.
- Tao set tu danh sach cu: O(m) trung binh.
- Lam sach danh sach moi: O(n) trung binh.
- Tra cuu set cho n ma: O(n) trung binh.

Tong:

```text
O(m + n) trung binh
```

Luu y: tra cuu set co the O(m) trong truong hop xau ly thuyet do va cham hash, nhung trung binh la O(1).

## 7. Phan tich bo nho phu

### clean_codes

Set `seen` va list `result` co the chua toi da n ma.

Bo nho phu: O(n).

### new_codes

Set ma cu co toi da m phan tu; danh sach ma moi da lam sach va danh sach ket qua co toi da n phan tu.

Bo nho phu: O(m + n).

## 8. Kiem thu

Chay lenh:

```bash
pytest -q
```

Bo kiem thu gom 5 test:

1. Du lieu mau va kiem tra giu thu tu.
2. Danh sach rong va cac chuoi chi co khoang trang.
3. Ma trung khac nhau ve chu hoa/chu thuong.
4. Tim ma moi theo du lieu mau.
5. Khong co ma moi va du lieu lon 60.000/60.000 phan tu.

Ket qua mong doi:

```text
5 passed
```

## 9. Do thoi gian thuc te

Khong dien so lieu benchmark neu chua chay tren may tinh. Co the dung `time.perf_counter()` de do thoi gian va lap lai nhieu lan, sau do lay gia tri trung vi.

Bang ghi ket qua:

| Kich thuoc m = n | Phien ban cu (giay) | Phien ban moi (giay) |
|---:|---:|---:|
| 5.000 | Can do thuc te | Can do thuc te |
| 10.000 | Can do thuc te | Can do thuc te |
| 20.000 | Can do thuc te | Can do thuc te |

Nhan xet ly thuyet:

- Neu tang gap doi ca m va n, thuat toan O(m*n) co xu huong tang khoang 4 lan.
- Thuat toan O(m+n) co xu huong tang khoang 2 lan.
- Thoi gian thuc te phu thuoc cau hinh may, phien ban Python va du lieu.

## 10. Vi sao khong sap xep theo bang chu cai?

Sap xep se tao thu tu theo bang chu cai, khong phai thu tu xuat hien dau tien.

Vi du, dau vao:

```python
["XANH50", "DEMMUA", "MUAXUAN"]
```

Sap xep co the tao:

```python
["DEMMUA", "MUAXUAN", "XANH50"]
```

Dieu nay khong dap ung yeu cau giu thu tu ban dau. Vi vay, giai phap phu hop la ket hop set de kiem tra trung va list de luu ket qua.

## 11. Ket luan

Phien ban moi da khac phuc cac loi cua phien ban cu: chuan hoa chuoi, loai ma rong, loai ma trung va giu thu tu xuat hien dau tien.

Ham `new_codes` su dung set de toi uu viec tra cuu ma cu, dua do phuc tap thoi gian trung binh tu O(n*m) xuong O(m+n).
