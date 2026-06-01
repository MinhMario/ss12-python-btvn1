cart_items = [
         {
         	"id": "P001", 
         	"name": "Dien thoai iPhone 15",
         	"number": 1,
         	"price": 25000000
         },
         {
         	"id": "P002",
         	"name": "Op lung Silicon", 
         	"number": 2, 
         	"price": 150000
         }
]
while True:
    print('''SHOPEE CART MANAGEMENT SYSTEM

1. Xem chi tiêt giỏ hàng & Tính tổng tiên
2. Thêm sản phẩm mới / Cộng dôn sô lượng
3. Cập nhật sô lượng của một sản phẩm
4. Xóa sản phẩm khỏi giỏ hàng
5. Thoát chưong trinh''')
    choice=input('Mời bạn chọn chức năng')
    if not choice.isdigit():
        print('Lựa chọn không hợp lệ')
    else:
        choice=int(choice)
        match choice:
            case 1:
                if not cart_items:
                    print("Giỏ hàng trống!")
                else:
                    print("\n—— CHI TIẾT GIỎ HÀNG ——")
                    print(f"{'STT':<4} | {'Mã SP':<6} | {'Tên Sản Phẩm':<25} | {'SL':>3} | {'Đơn Giá':>15} | {'Thành Tiền':>15}")
                    print("-" * 80)

                    total_quantity = 0
                    total_price    = 0

                    for i, item in enumerate(cart_items, start=1):
                        thanh_tien     = item["number"] * item["price"]
                        total_quantity += item["number"]
                        total_price    += thanh_tien

                        print(f"{i:<4} | {item['id']:<6} | {item['name']:<25} | {item['number']:>3} | {item['price']:>13,}đ | {thanh_tien:>13,}đ")
                        print(f"\n Tổng số lượng sản phẩm trong giỏ: {total_quantity}")
                        print(f"TỔNG TIỀN THANH TOÁN {total_price:,}đ")
            case 2:
                add_id=input('Nhập id sản phẩm')
                found=False
                for item in cart_items:
                    if(add_id==item["id"]):
                        quantity=input('Nhập số lượng cần thêm')
                        if not quantity.isdigit() or int(quantity)<=0:
                            print('Số lượng không hợp lệ')
                            break
                        quantity=int(quantity)
                        item['number']+=quantity
                        found=True
                        break
                if not found:
                        name=input('Nhập tên sản phẩm cần thêm')
                        quantity=input('Nhập số lượng cần thêm')
                        if not quantity.isdigit() or int(quantity)<=0:
                            print('Số lượng không hợp lệ')
                            continue
                        quantity=int(quantity)
                        price=input('Nhập đơn giá sản phẩm')
                        if not price.isdigit() or int(price)<0:
                            print('Số lượng không hợp lệ')
                            continue
                        price=int(price)
                        cart_items.append({'id':add_id,'name':name,'number':quantity,'price':price})
            case 3:
                update_id = input("Nhập ID sản phẩm cần cập nhật: ")
                found = False
                for item in cart_items:
                    if update_id == item["id"]:
                        found = True
                        quantity = input("Nhập số lượng mới: ")
                        if not quantity.isdigit() or int(quantity) <= 0:
                            print("Số lượng không hợp lệ!")
                            break
                        item["number"] = int(quantity)
                        print(f"Đã cập nhật số lượng sản phẩm {item['name']} thành {quantity}!")
                        break
                if not found:
                    print("Mã sản phẩm không tồn tại trong giỏ hàng.")

            case 4:
                delete_id = input("Nhập ID sản phẩm cần xóa: ")
                found = False
                for item in cart_items:
                    if delete_id == item["id"]:
                        cart_items.remove(item)
                        print(f"Đã xóa sản phẩm {item['name']} khỏi giỏ hàng!")
                        found = True
                        break
                if not found:
                    print("Mã sản phẩm không tồn tại trong giỏ hàng.")

            case 5:
                print("Thoát chương trình. Tạm biệt!")
                break

            case _:
                print("Lựa chọn không hợp lệ! Vui lòng nhập từ 1 đến 5.")
                
                            
                        
                                  