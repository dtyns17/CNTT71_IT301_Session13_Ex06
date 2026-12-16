"""Xu ly va lam sach ma khuyen mai."""


def clean_codes(codes):
    """Chuan hoa ma khuyen mai va loai bo ma rong/trung lap.

    - Xoa khoang trang o hai dau.
    - Chuyen ma ve chu hoa.
    - Bo qua chuoi rong.
    - Giu lai lan xuat hien dau tien cua moi ma.
    """
    seen = set()
    result = []

    for code in codes:
        normalized = code.strip().upper()

        if normalized and normalized not in seen:
            seen.add(normalized)
            result.append(normalized)

    return result


def new_codes(existing, incoming):
    """Tra ve cac ma trong incoming chua co trong existing.

    Ket qua duoc chuan hoa, khong trung lap va giu thu tu incoming.
    """
    existing_set = set(clean_codes(existing))
    incoming_clean = clean_codes(incoming)

    return [code for code in incoming_clean if code not in existing_set]


if __name__ == "__main__":
    batch = [
        "XANH50",
        " xanhtet ",
        "GIAM20",
        "",
        "XANH50",
        "Giam20 ",
        "SANBAY",
        "   ",
    ]

    print("Sau khi lam sach:", clean_codes(batch))

    old_batch = ["GIAM20", "sanbay"]
    incoming_batch = [
        "SANBAY",
        "DEMMUA",
        "giam20",
        "DEMMUA",
        "MUAXUAN",
    ]
    print("Ma moi:", new_codes(old_batch, incoming_batch))

    existing_large = [f"M{i:06d}" for i in range(60000)]
    incoming_large = [f"M{i:06d}" for i in range(30000, 90000)]
    print("Dot lon:", len(new_codes(existing_large, incoming_large)), "ma moi")
