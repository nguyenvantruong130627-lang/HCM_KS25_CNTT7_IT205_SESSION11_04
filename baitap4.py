# Khởi tạo danh sách sản phẩm ban đầu theo yêu cầu bối cảnh
product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

# Vòng lặp chạy chương trình chính
while True:
    # Hiển thị Menu chức năng
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")
    print("==========================================")
    
    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()
    
    # Sử dụng cấu trúc rẽ nhánh match-case (Python 3.10+) hoặc if-elif
    match choice:
        case '1':
            print("\n--- DANH SÁCH SẢN PHẨM HIỆN TẠI ---")
            if not product_list:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                # Duyệt danh sách sản phẩm và xử lý logic hiển thị trạng thái
                for index, prod in enumerate(product_list, start=1):
                    stock = prod["quantity"]
                    
                    # Phân loại trạng thái tồn kho theo quy định mẫu
                    if stock == 0:
                        status = "Hết hàng"
                    elif stock <= 5:
                        status = "Sắp hết hàng"
                    else:
                        status = "Còn hàng"
                        
                    print(f"{index}. Mã SP: {prod['product_id']} | Tên: {prod['product_name']} | "
                          f"Giá: {prod['price']} | Tồn kho: {stock} | Đã bán: {prod['sold']} | Trạng thái: {status}")
        
        case '2':
            print("\n--- BÁN SẢN PHẨM CHO KHÁCH HÀNG ---")
            # Bẫy 1: Chuẩn hóa mã sản phẩm đầu vào
            buy_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
            
            # Bẫy 2: Kiểm tra sản phẩm tồn tại hay không
            target_product = None
            for prod in product_list:
                if prod["product_id"] == buy_id:
                    target_product = prod
                    break
            
            if target_product is None:
                print("Không tìm thấy sản phẩm cần bán!")
            else:
                # Nhập số lượng dạng chuỗi để thực hiện bẫy dữ liệu an toàn
                buy_qty_str = input("Nhập số lượng khách mua: ").strip()
                
                # Bẫy 3: Kiểm tra số lượng nhập vào có phải số nguyên dương (> 0)
                if not buy_qty_str.isdigit() or int(buy_qty_str) <= 0:
                    print("Số lượng mua không hợp lệ!")
                else:
                    buy_qty = int(buy_qty_str)
                    
                    # Bẫy 4: Kiểm tra số lượng mua vượt quá tồn kho
                    if buy_qty > target_product["quantity"]:
                        print("Số lượng trong kho không đủ để bán!")
                    else:
                        # Tiến hành cập nhật dữ liệu khi thông tin hợp lệ
                        target_product["quantity"] -= buy_qty
                        target_product["sold"] += buy_qty
                        total_payment = buy_qty * target_product["price"]
                        
                        print("==== THANH TOÁN THÀNH CÔNG ====")
                        print(f"Sản phẩm: {target_product['product_name']}")
                        print(f"Số lượng: {buy_qty}")
                        print(f"Tổng tiền thanh toán: {total_payment} VND")
                        
        case '3':
            print("\n--- NHẬP THÊM HÀNG VÀO KHO ---")
            # Bẫy 1: Chuẩn hóa mã sản phẩm nhập kho
            import_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
            
            # Bẫy 2: Kiểm tra sản phẩm tồn tại hay không
            target_product = None
            for prod in product_list:
                if prod["product_id"] == import_id:
                    target_product = prod
                    break
                    
            if target_product is None:
                print("Không tìm thấy sản phẩm cần nhập kho!")
            else:
                import_qty_str = input("Nhập số lượng nhập thêm: ").strip()
                
                # Bẫy 3: Kiểm tra số lượng nhập kho hợp lệ
                if not import_qty_str.isdigit() or int(import_qty_str) <= 0:
                    print("Số lượng nhập kho không hợp lệ!")
                else:
                    import_qty = int(import_qty_str)
                    
                    # Cập nhật cộng thêm vào kho hàng
                    target_product["quantity"] += import_qty
                    print(f"Đã nhập thêm {import_qty} sản phẩm '{target_product['product_name']}' vào kho thành công!")
                    
        case '4':
            print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
            
            # Kiểm tra xem đã có bất kì sản phẩm nào được bán ra chưa
            total_items_sold = sum(prod["sold"] for prod in product_list)
            
            if total_items_sold == 0:
                print("Chưa có doanh thu phát sinh.")
            else:
                total_revenue = 0
                best_seller_name = ""
                max_sold_quantity = -1
                
                # Duyệt danh sách tính toán dữ liệu báo cáo
                for index, prod in enumerate(product_list, start=1):
                    item_revenue = prod["price"] * prod["sold"]
                    total_revenue += item_revenue
                    
                    # Tìm sản phẩm bán chạy nhất dựa trên số lượng bán ra cao nhất
                    if prod["sold"] > max_sold_quantity:
                        max_sold_quantity = prod["sold"]
                        best_seller_name = prod["product_name"]
                    
                    print(f"{index}. {prod['product_name']} | Đã bán: {prod['sold']} | Doanh thu: {item_revenue}")
                
                print("------------------------------------------")
                print(f"Tổng doanh thu: {total_revenue}")
                print(f"Sản phẩm bán chạy nhất: {best_seller_name}")
                
        case '5':
            # Thoát chương trình
            print("Thoát chương trình.")
            break
            
        case _:
            # Bẫy 5: Người dùng chọn sai mã tính năng trên menu chính
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")