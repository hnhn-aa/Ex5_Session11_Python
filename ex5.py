inventory = [
    {
        "id": "SP001",
        "name": "Áo polo nam",
        "price": 299000,
        "stock": 20,
        "sold": 5,
        "returned": 1,
        "discount": 0
    },
    {
        "id": "SP002",
        "name": "Quần kaki nam",
        "price": 399000,
        "stock": 8,
        "sold": 3,
        "returned": 0,
        "discount": 10
    },
    {
        "id": "SP003",
        "name": "Váy công sở nữ",
        "price": 459000,
        "stock": 3,
        "sold": 7,
        "returned": 1,
        "discount": 15
    }
]

while True:
    choice = input('''
    ----- HỆ THỐNG QUẢN LÝ GIAO DỊCH CỬA HÀNG YODY -----
    1. Hiển thị danh sách sản phẩm
    2. Bán sản phẩm cho khách hàng
    3. Xử lý đổi trả sản phẩm
    4. Áp dụng giảm giá cho sản phẩm
    5. Nhập thêm hàng vào kho cửa hàng
    6. Thoát chương trình
    Nhập lựa chọn của bạn: ''').strip()
    match choice:
        case "1":
            if not inventory:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("Danh sách sản phẩm hiện tại:")
                for index, item in enumerate(inventory, start=1):
                    if item["stock"] == 0:
                        status = "Hết hàng"
                    elif item["stock"] <= 5:
                        status = "Sắp hết hàng"
                    else:
                        status = "Còn hàng"
                    
                    print(f"{index}. Mã SP: {item['id']} | Tên: {item['name']} | Giá: {item['price']} | Tồn kho: {item['stock']} | Đã bán: {item['sold']} | Đổi trả: {item['returned']} | Giảm giá: {item['discount']}% | Trạng thái: {status}")
        case "2":
            query = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
            target = None
            for item in inventory:
                if item["id"] == query:
                    target = item
                    break
            
            if target is None:
                print("Không tìm thấy sản phẩm cần bán")
                continue
                
            entry = input("Nhập số lượng khách mua: ").strip()
            if not entry.isdigit():
                print("Số lượng mua không hợp lệ!")
                continue
                
            quantity = int(entry)
            if quantity <= 0:
                print("Số lượng mua không hợp lệ!")
                continue
                
            if quantity > target["stock"]:
                print("Số lượng trong kho không đủ để bán")
                continue
                
            target["stock"] -= quantity
            target["sold"] += quantity
            
            discounted_price = target["price"] * (100 - target["discount"]) / 100
            total = discounted_price * quantity
            print(f"Bán hàng thành công! Tổng tiền khách cần thanh toán: {total} VND")
        case "3":
            query = input("Nhập mã sản phẩm khách muốn đổi/trả: ").strip().upper()
            target = None
            for item in inventory:
                if item["id"] == query:
                    target = item
                    break
                    
            if target is None:
                print("Không tìm thấy sản phẩm cần đổi trả")
                continue
                
            entry = input("Nhập số lượng đổi/trả: ").strip()
            if not entry.isdigit():
                print("Số lượng đổi/trả không hợp lệ!")
                continue
                
            quantity = int(entry)
            if quantity <= 0:
                print("Số lượng đổi/trả không hợp lệ!")
                continue
                
            if quantity > target["sold"]:
                print("Số lượng đổi/trả không được vượt quá số lượng đã bán")
                continue
                
            target["sold"] -= quantity
            target["stock"] += quantity
            target["returned"] += quantity
            
            discounted_price = target["price"] * (100 - target["discount"]) / 100
            refund = discounted_price * quantity
            print(f"Xử lý đổi trả thành công! Số tiền hoàn lại cho khách: {refund} VND")
        case "4":
            query = input("Nhập mã sản phẩm cần áp dụng giảm giá: ").strip().upper()
            target = None
            for item in inventory:
                if item["id"] == query:
                    target = item
                    break
                    
            if target is None:
                print("Không tìm thấy sản phẩm cần bán")
                continue
                
            entry = input("Nhập phần trăm giảm giá: ").strip()
            if not entry.isdigit():
                print("Phần trăm giảm giá không hợp lệ")
                continue
                
            discount = int(entry)
            if discount < 0 or discount > 70:
                print("Phần trăm giảm giá không hợp lệ")
                continue
                
            target["discount"] = discount
            print(f"Cập nhật phần trăm giảm giá thành công cho sản phẩm {target['name']}!")
        case "5":
            query = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()
            target = None
            for item in inventory:
                if item["id"] == query:
                    target = item
                    break
            
            if target is None:
                print("Không tìm thấy sản phẩm!")
                continue
                
            entry = input("Nhập số lượng nhập thêm: ").strip()
            if not entry.isdigit():
                print("Số lượng nhập kho không hợp lệ!")
                continue
                
            quantity = int(entry)
            if quantity <= 0:
                print("Số lượng nhập kho không hợp lệ!")
                continue
                
            target["stock"] += quantity
            print(f"Nhập kho thành công! Tồn kho hiện tại của {target['name']}: {target['stock']}")
        case "6":
            print("Thoát chương trình. Sau đó dừng chương trình.")
            break         
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")