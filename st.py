product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5,
        "returned": 1,
        "discount": 0
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3,
        "returned": 0,
        "discount": 10
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7,
        "returned": 1,
        "discount": 15
    }
]
while True:
    choice = input('''
===== HỆ THỐNG QUẢN LÝ GIAO DỊCH CỬA HÀNG YODY =====
1. Hiển thị danh sách sản phẩm
2. Bán sản phẩm cho khách hàng
3. Xử lý đổi trả sản phẩm
4. Áp dụng giảm giá cho sản phẩm
5. Nhập thêm hàng vào kho cửa hàng
6. Thoát chương trình
> Nhập lựa chọn: ''')
    print()
    if choice == '1':
        if len(product_list) == 0:
            print('Danh sách sản phẩm hiện đang trống')
        else:
            print('Danh sách sản phẩm hiện tại:')
            for index, product in enumerate(product_list):
                print(f'{index}. Mã SP: {product["product_id"]} | Tên: {product["product_name"]} | Giá: {product['price']} | Tồn kho: {product['quantity']} | Đã bán: {product['sold']} | Đổi trả: {product['returned']} | Giảm giá: {product['discount']}% | Trạng thái: {'Hết hàng' if product['quantity'] == 0 else ('Sắp hết hàng' if product['quantity'] <= 5 else 'Còn hàng')}')
    elif choice == '2':
        check = False
        buy_id = input('Nhập mã sản phẩm khách muốn mua: ').strip().upper()
        buy_qty = input('Nhập số lượng khách mua: ')
        for i, product in enumerate(product_list):
            if product['product_id'] == buy_id:
                find_index = i
                pro_qty = product["quantity"]
                check = True
                break
        if not(check):
            print('Không tìm thấy mã sản phẩm cần bán!')
        elif not(buy_qty.isdigit()):
            print('Số lượng mua không hợp lệ')
        elif int(buy_qty) <= 0:
            print('Số lượng mua không hợp lệ')
        elif int(buy_qty) > pro_qty:
            print('Số lượng trong kho không đủ để bán')
        else:
            buy_qty = int(buy_qty)
            product_list[find_index]['quantity'] = pro_qty - buy_qty
            product_list[find_index]['sold'] = product_list[find_index]['sold'] + buy_qty
            print(f'Tổng tiền cần thanh toán: {((product_list[find_index]['price'] * (100 - product_list[find_index]['discount']) / 100 ) * buy_qty):,}đ')
    elif choice == '3':
        check = False
        return_id = input('Nhập mã sản phẩm khách muốn đổi/trả: ').strip().upper()
        return_qty = input('Nhập số lượng đổi/trả: ')
        for i, product in enumerate(product_list):
            if product['product_id'] == return_id:
                find_index = i
                pro_sold = product["sold"]
                check = True
                break
        if not(check):
            print('Không tìm thấy mã sản phẩm cần đổi/trả!')
        elif not(return_qty.isdigit()):
            print('Số lượng mua không hợp lệ')
        elif int(return_qty) <= 0:
            print('Số lượng mua không hợp lệ')
        elif int(return_qty) > pro_sold:
            print('Số lượng đổi/trả không được vượt quá số lượng đã bán')
        else:
            product_list[find_index]['sold'] -= return_qty
            product_list[find_index]['quantity'] += return_qty
            product_list[find_index]['returned'] += return_qty
            print(f'Số tiền hoàn lại theo giá hiện tại sau giảm giá: {((product_list[find_index]['price'] * (100 - product_list[find_index]['discount']) / 100 ) * return_qty):,}đ')
    elif choice == '4':
        check = False
        discount_id = input('Nhập mã sản phẩm cần nhập thêm: ').strip().upper()
        new_discount = input('Nhập số lượng nhập thêm: ')
        for i, product in enumerate(product_list):
            if product['product_id'] == discount_id:
                find_index = i
                check = True
                break
        if not(check):
            print('Không tìm thấy mã sản phẩm cần cập nhật giảm giá')
        elif not(new_discount.isdigit()):
            print('Phần trăm giảm giá không hợp lệ')
        elif int(new_discount) < 0 or int(new_discount) > 70:
            print('Phần trăm giảm giá không hợp lệ')
        else:
            product_list[find_index]['discount'] = new_discount
    elif choice == '5':
        check = False
        add_id = input('Nhập mã sản phẩm cần nhập thêm: ').strip().upper()
        add_qty = input('Nhập số lượng nhập thêm: ')
        for i, product in enumerate(product_list):
            if product['product_id'] == add_id:
                find_index = i
                check = True
                break
        if not(check):
            print('Không tìm thấy mã sản phẩm cần mua!')
        elif not(add_qty.isdigit()):
            print('Số lượng nhập kho không hợp lệ')
        elif int(add_qty) <= 0:
            print('Số lượng nhập kho không hợp lệ')
        else:
            product_list[find_index]['quantity'] = product_list[find_index]['quantity'] + int(add_qty)
    elif choice == '6':
        print('Thoát chương trình.Sau đó dừng chương trình.')
        break
    else:
        print('Lựa chọn không hợp lệ", vui lòng nhập lại!')