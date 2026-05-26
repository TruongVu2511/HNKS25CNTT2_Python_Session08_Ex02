coupon_list = []
product_desc = ""

while True:
    print("""
    +===========================================================+
    |        HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPEE          |
    +===========================================================+
    |  1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê         |
    |  2. Chuẩn hóa tên shop                                   |
    |  3. Kiểm tra mã giảm giá hợp lệ                          |
    |  4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm    |
    |  5. Thoát chương trình                                   |
    +===========================================================+
    > Mời bạn chọn chức năng (1-5):
    """)    
    choice = int(input("Mời bạn nhập lựa chọn (1-5) : "))
    match choice:
        case 1:
            shop_name = input("Nhập tên shop: ")
            product_name = input("Nhập tên sản phẩm: ")
            product_desc = input("Nhập mô tả sản phẩm: ")
            category_name = input("Nhập danh mục sản phẩm: ")
            keyword_list = input("Nhập từ khóa tìm kiếm: ")
            if shop_name.strip() == "":
                print("Tên shop không được bỏ trống")
                continue
            if product_desc.strip() == "":
                print("Mô tả sản phẩm không được rỗng")
                continue
            shop_name = shop_name.strip()
            product_name = product_name.strip().title()
            product_desc = product_desc.strip()

            desc_len = len(product_desc)
            category_name = " ".join(category_name.strip().split()).lower()

            keyword_arr = keyword_list.split(",")
            for i in range(len(keyword_arr)):
                keyword_arr[i] = keyword_arr[i].strip()
            keyword_count = len(keyword_arr)

            print("\n===== BÁO CÁO THỐNG KÊ =====")
            print(f"Tên shop: {shop_name}")
            print(f"Tên sản phẩm: {product_name}")
            print(f"Mô tả sản phẩm: {product_desc}")
            print(f"Độ dài mô tả: {desc_len}")
            print(f"Danh mục sản phẩm: {category_name}")
            print(f"Danh sách từ khóa: {keyword_arr}")
            print(f"Số lượng từ khóa: {keyword_count}")
            print(f"Mô tả chữ thường: {product_desc.lower()}")
            print(f"Mô tả chữ hoa: {product_desc.upper()}")
        case 2:
            shop_name = input("Nhập tên shop: ")
            if shop_name.strip() == "":
                print("Tên shop không được bỏ trống")
                continue
            old_name = shop_name
            shop_name = shop_name.strip().lower()
            shop_name = "-".join(shop_name.split())
            if shop_name.startswith("shop-") == False:
                shop_name = "shop-" + shop_name
            print(f"Tên shop ban đầu: {old_name}")
            print(f"Tên shop sau chuẩn hóa: {shop_name}")
        case 3:
            coupon_code = input("Nhập mã giảm giá: ")
            if coupon_code == "":
                print("Mã giảm giá không được rỗng")
            elif " " in coupon_code:
                print("Mã giảm giá không được chứa khoảng trắng")
            elif len(coupon_code) < 6 or len(coupon_code) > 12:
                print("Mã giảm giá phải từ 6 đến 12 ký tự")
            elif coupon_code != coupon_code.upper():
                print("Mã giảm giá phải viết hoa toàn bộ")
            elif coupon_code.isalnum() == False:
                print("Mã giảm giá chỉ được chứa chữ cái và chữ số")
            elif coupon_code.startswith("SALE") == False:
                print("Mã giảm giá phải bắt đầu bằng SALE")
            else:
                print("Mã giảm giá hợp lệ")
                coupon_list.append(coupon_code)
                print("Danh sách mã giảm giá hiện tại:")
                print(coupon_list)
        case 4:
            if product_desc.strip() == "":
                print("Chưa có mô tả sản phẩm")
                continue
            find_word = input("Nhập từ khóa cần tìm: ")
            replace_word = input("Nhập từ khóa thay thế: ")
            if find_word in product_desc:
                total = product_desc.count(find_word)
                new_desc = product_desc.replace(find_word, replace_word)
                print(f"Số lần xuất hiện của từ khóa: {total}")
                print("Mô tả sau khi thay thế:")
                print(new_desc)
            else:
                print("Không tìm thấy từ khóa")
        case 5:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại")