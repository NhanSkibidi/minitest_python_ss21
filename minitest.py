import logging

logging.basicConfig(
    filename="product_manager.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

product_db = [
    {
        "product_id": "P01",
        "product_name": "Coca Cola",
        "price": 15000,
        "quantity": 15
    },
    {
        "product_id": "P02",
        "product_name": "Pepsi",
        "price":12000,
        "quantity": 20
    },
{
        "product_id": "P03",
        "product_name": "Sprite",
        "price": 20000,
        "quantity": 18
    }
]


def display_products(products):
    if not products:
        print("Chưa có sản phẩm nào"); return
    print("STT | ID | TÊN SẢN PHẨM | GIÁ | SỐ LƯỢNG")
    for stt, p in enumerate(products, start=1):
        print(f"{stt} | {p['product_id']} | {p['product_name']} | {p['price']} | {p['quantity']}")
    logging.info("User viewed product list.")

def add_product(products):
    print("===== THÊM SẢN PHẨM =====")
    product_id = input("Nhập mã sản phẩm: ").upper()
    if any(p["product_id"].upper() == product_id for p in products):
        print("Mã sản phẩm đã tồn tại."); logging.warning(f"Duplicate product ID {product_id}"); return
    product_name = input("Nhập tên sản phẩm: ")
    while True:
        try:
            price = float(input("Nhập giá: "))
            if price <= 0: print("Giá phải > 0."); continue
            break
        except ValueError: print("Giá phải là số."); logging.warning("Invalid price input")
    while True:
        try:
            quantity = int(input("Nhập số lượng: "))
            if quantity <= 0: print("Số lượng phải > 0."); continue
            break
        except ValueError: print("Số lượng phải là số."); logging.warning("Invalid quantity input")
    products.append({"product_id": product_id, "product_name": product_name, "price": price, "quantity": quantity})
    print("Thêm sản phẩm thành công."); logging.info(f"Added new product {product_id}")

def update_product(products):
    print("===== CẬP NHẬT SẢN PHẨM =====")
    product_id = input("Nhập mã sản phẩm cần sửa: ").upper()
    for p in products:
        if p["product_id"].upper() == product_id:
            product_name = input("Nhập tên mới: ")
            while True:
                try:
                    price = float(input("Nhập giá mới: "))
                    if price <= 0: print("Giá phải > 0"); continue
                    break
                except ValueError: print("Giá phải là số")
            while True:
                try:
                    quantity = int(input("Nhập số lượng mới: "))
                    if quantity <= 0: print("Số lượng phải > 0"); continue
                    break
                except ValueError: print("Số lượng phải là số")
            p.update({"product_name": product_name, "price": price, "quantity": quantity})
            print("Cập nhật thành công."); logging.info(f"Updated product {product_id}"); return
    print("Không tìm thấy sản phẩm."); logging.warning(f"Product {product_id} not found")

def main():
    while True:
        print("""
===== HỆ THỐNG QUẢN LÝ SẢN PHẨM =====
1. Hiển thị sản phẩm
2. Thêm sản phẩm
3. Cập nhật sản phẩm
4. Thoát
==============================""")
        try: choice = int(input("Chọn chức năng: "))
        except ValueError: print("Phải nhập số."); continue
        match choice:
            case 1: display_products(product_db)
            case 2: add_product(product_db)
            case 3: update_product(product_db)
            case 4: print("Cảm ơn bạn đã sử dụng chương trình."); logging.info("System closed."); break
            case _: print("Lựa chọn không hợp lệ.")

if __name__ == "__main__":
    main()
