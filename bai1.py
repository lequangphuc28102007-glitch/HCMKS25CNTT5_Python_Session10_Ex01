cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]

while True:

    print("\n===== HỆ THỐNG QUẢN LÝ GIỎ HÀNG SHOPEE =====")
    print("1. Xem chi tiết giỏ hàng và Tổng tiền")
    print("2. Thêm sản phẩm mới hoặc Tăng số lượng")
    print("3. Cập nhật số lượng sản phẩm")
    print("4. Xóa sản phẩm khỏi giỏ hàng")
    print("5. Thoát chương trình")

    choice = input("Nhập lựa chọn: ").strip()

    if choice == "1":

        print("\n===== GIỎ HÀNG SHOPEE =====")

        total_quantity = 0
        total_money = 0

        for item in cart_items:

            product_id = item[0]
            product_name = item[1]
            quantity = item[2]
            price = item[3]

            print(
                f"{product_id:6}"
                f"{product_name:25}"
                f"{quantity:5}"
                f"{price:,}"
            )

            total_quantity += quantity
            total_money += quantity * price

        print("\nTổng số lượng:", total_quantity)
        print("Tổng tiền:", f"{total_money:,}")

    elif choice == "2":

        product_id = input("Nhập mã sản phẩm: ").strip().upper()
        product_name = input("Nhập tên sản phẩm: ").strip()

        try:
            quantity = int(input("Nhập số lượng: "))
            price = int(input("Nhập đơn giá: "))

            if quantity <= 0 or price <= 0:
                print("Số lượng và đơn giá phải lớn hơn 0.")
                continue

            found = False

            for item in cart_items:

                if item[0] == product_id:

                    item[2] += quantity
                    found = True

                    print("Sản phẩm đã tồn tại, đã cộng dồn số lượng.")

                    break

            if not found:

                cart_items.append(
                    [
                        product_id,
                        product_name,
                        quantity,
                        price
                    ]
                )

                print("Đã thêm sản phẩm mới.")

        except:
            print("Vui lòng nhập đúng định dạng số.")

    elif choice == "3":

        product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()

        try:

            new_quantity = int(input("Nhập số lượng mới: "))

            if new_quantity <= 0:
                print("Số lượng phải lớn hơn 0.")
                continue

            found = False

            for item in cart_items:

                if item[0] == product_id:

                    item[2] = new_quantity
                    found = True

                    print("Cập nhật số lượng thành công.")

                    break

            if not found:

                print("Mã sản phẩm không tồn tại trong giỏ hàng.")

        except:
            print("Vui lòng nhập số hợp lệ.")

    elif choice == "4":

        product_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()

        found = False

        for item in cart_items:

            if item[0] == product_id:

                cart_items.remove(item)

                found = True

                print("Đã xóa sản phẩm khỏi giỏ hàng.")

                break

        if not found:

            print("Mã sản phẩm không tồn tại trong giỏ hàng.")

    elif choice == "5":
        print("Thoát chương trình.")
        break
    
    else:
        print(
            "Lựa chọn không hợp lệ, vui lòng nhập lại!"
        )