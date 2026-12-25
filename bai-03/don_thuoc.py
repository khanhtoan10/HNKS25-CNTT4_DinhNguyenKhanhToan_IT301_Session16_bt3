"""Gom đơn thuốc theo khách cho Nhà thuốc An Khang: tạo đơn, tra đơn của khách, thuốc mua nhiều nhất, hủy đơn."""


def make_book():
    """Có sẵn. Sổ đơn mẫu: 3 đơn của 2 khách."""
    book = {"orders": {}, "by_phone": {}, "next": 1}
    for phone, items in (("0912345678", "PARA x2, VITC x1"), ("0987654321", "AMOX x1"), ("0912345678", "VITC x3")):
        add_order(book, phone, items)
    return book


def clean_phone(phone_text):
    """Bỏ khoảng trắng; số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0."""
    phone = "".join(phone_text.split())
    if not (len(phone) == 10 and phone.isascii() and phone.isdigit() and phone.startswith("0")):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")
    return phone


def parse_items(text):
    """List (mã thuốc, số lượng) từ chuỗi kiểu "PARA x2, VITC x1"."""
    items = []
    seen = set()
    for part in text.split(","):
        part = part.strip()
        tokens = part.split()
        if len(tokens) != 2:
            raise ValueError(f"Dòng thuốc sai dạng: {part}")
        code = tokens[0].upper()
        qty_text = tokens[1]
        if not (2 <= len(code) <= 8 and code.isascii() and code.isalnum()):
            raise ValueError(f"Dòng thuốc sai dạng: {part}")
        if not (qty_text[:1] in ("x", "X") and qty_text[1:].isascii() and qty_text[1:].isdigit()):
            raise ValueError(f"Dòng thuốc sai dạng: {part}")
        qty = int(qty_text[1:])
        if not 1 <= qty <= 10:
            raise ValueError(f"Dòng thuốc sai dạng: {part}")
        if code in seen:
            raise ValueError(f"Thuốc lặp trong đơn: {code}")
        seen.add(code)
        items.append((code, qty))
    return items


def add_order(book, phone_text, items_text):
    """Tạo đơn mới; trả mã đơn DTxxxx."""
    phone = clean_phone(phone_text)
    items = parse_items(items_text)
    code = f"DT{book['next']:04d}"
    book["next"] += 1
    book["orders"][code] = (phone, items)
    book["by_phone"].setdefault(phone, []).append(code)
    return code


def orders_of(book, phone_text):
    """List mã đơn của khách theo thứ tự tạo."""
    phone = clean_phone(phone_text)
    codes = book["by_phone"].get(phone)
    if not codes:
        raise ValueError(f"Khách {phone} chưa có đơn")
    return list(codes)


def top_medicine(book, phone_text):
    """(mã thuốc, tổng số lượng) khách mua nhiều nhất; bằng nhau thì thuốc xuất hiện trước."""
    totals = {}
    for code in orders_of(book, phone_text):
        for medicine, qty in book["orders"][code][1]:
            totals[medicine] = totals.get(medicine, 0) + qty
    best = None
    for medicine, total in totals.items():
        if best is None or total > best[1]:
            best = (medicine, total)
    return best


def cancel_order(book, order_text):
    """Hủy đơn; trả số điện thoại của đơn."""
    code = order_text.strip().upper()
    if code not in book["orders"]:
        raise ValueError(f"Không có đơn {code}")
    phone = book["orders"].pop(code)[0]
    book["by_phone"][phone].remove(code)
    if not book["by_phone"][phone]:
        del book["by_phone"][phone]
    return phone
