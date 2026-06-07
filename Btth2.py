import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5",
    "P04-Sạc Dự Phòng-300000",
    "P05-Loa Máy Tính-400000VND-4.2"
]

def main_menu():
    while True:
        print("============= E-COMMERCE ANALYTICS =============")
        print("1. Hiển thị tem nhãn sản phẩm (format_map & F-String)")
        print("2. Sắp xếp sản phẩm thông minh (sort key)")
        print("3. Tính tổng giá trị kho hàng (reduce)")
        print("4. Đóng hệ thống")
        print("================================================")
        choice = input("Chọn chức năng (1-4): ").strip()
        choice = int(choice)

        if choice == '1':
            show_product_labels()
        elif choice == '2':
            sort_products_smart()
        elif choice == '3':
            calculate_total_inventory()
        elif choice == '4':
            print("Thoát chương trình. Tạm biệt.")
            break
        else:
            print("Lựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 4.")

def parse_product(prod_str):
    try:
        parts = prod_str.split('-')
        if len(parts) != 4:
            raise IndexError("Thiếu trường dữ liệu")
        ma_sp, ten_sp, gia_str, rating_str = parts
        
        if not gia_str.isdigit():
            raise ValueError(f"Giá tiền '{gia_str}' không hợp lệ (chứa ký tự lạ)")
            
        return {
            "ma": ma_sp,
            "ten": ten_sp,
            "gia": int(gia_str),
            "rating": float(rating_str)
        }
    except IndexError:
        ma_tam = prod_str.split('-')[0] if prod_str else "Unknown"
        print(f">> [LỖI DATA] Bỏ qua sản phẩm [{ma_tam}] do sai cấu trúc cấu trúc dữ liệu.")
        return None
    except ValueError as e:
        ma_tam = prod_str.split('-')[0] if prod_str else "Unknown"
        print(f">> [LỖI ĐỊNH DẠNG] Bỏ qua sản phẩm [{ma_tam}]: {e}")
        return None


def show_product_labels():
    """Chức năng 1: Hiển thị tem nhãn sản phẩm sử dụng format_map và F-String"""
    print("--- DANH SÁCH TEM NHÃN ---")

    template = "Mã: {ma} | Tên: {ten} | Giá: {gia_format} VND | Rating: {rating}*"
    
    for prod_str in product_list:
        prod_data = parse_product(prod_str)
        if not prod_data:
            continue

        prod_data["gia_format"] = f"{prod_data['gia']:,}"
        prod_data["ten"] = f"{prod_data['ten']}"
        
        print(template.format_map(prod_data))

def sort_products_smart():
    """Chức năng 2: Sắp xếp sản phẩm thông minh (Rating giảm dần, Giá tăng dần)"""
    global product_list
    print("--- SẮP XẾP SẢN PHẨM ---")
    valid_products = []
    for prod in product_list:
        if parse_product(prod) is not None:
            valid_products.append(prod)
            
    valid_products.sort(key=lambda item: (
        -float(item.split('-')[3]), 
        int(item.split('-')[2])
    ))
    
    product_list = valid_products
    print("Đã sắp xếp thành công! Cập nhật danh sách:")
    for i, prod in enumerate(product_list, 1):
        print(f"{i}. {prod}")

def calculate_total_inventory():
    """Chức năng 3: Tính tổng giá trị kho hàng bằng functools.reduce"""
    print("--- TỔNG GIÁ TRỊ KHO ---")
    prices = []
    for prod in product_list:
        prod_data = parse_product(prod)
        if prod_data:
            prices.append(prod_data["gia"])
            
    if not prices:
        print("Không có sản phẩm hợp lệ để tính tổng.")
        return 0

    total_value = functools.reduce(lambda acc, curr: acc + curr, prices)

    print(f"Tổng giá trị các mặt hàng hiện tại là: {total_value:,} VND.")
    return total_value

main_menu()