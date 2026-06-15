inventory = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]

def show_inventory(inventory_list):
    print("\n" + "="*15 + " DANH SÁCH HÀNG TỒN KHO " + "="*15)
    if len(inventory_list) == 0:
        print("Kho hàng hiện đang trống!")
        print("=" * 54)
        return
    print(f"{'ID':<10}{'Tên hàng hóa':<25}{'Số lượng tồn':<15}")
    print("-" * 54)
    for item in inventory_list:
        print(f"{item['id']:<10}{item['name']:<25}{item['quantity']:<15}")
    print("=" * 54)

def add_item(inventory_list):
    print("\n" + "="*15 + " NHẬP THÊM HÀNG HÓA MỚI " + "="*15)
    while True:
        item_id = input("Nhập mã hàng hóa (ID): ").strip()
        if item_id == "":
            print("Lỗi: Mã hàng hóa không được để trống! Vui lòng nhập lại.")
            continue
        id_trung = False
        for item in inventory_list:
            if item['id'].upper() == item_id.upper():
                id_trung = True
                break
        if id_trung:
            print(f"Lỗi: Mã ID '{item_id}' đã tồn tại. Vui lòng nhập mã khác!")
            continue
        break

    while True:
        name = input("Nhập tên hàng hóa: ").strip()
        if name == "":
            print("Lỗi: Tên hàng hóa không được để trống! Vui lòng nhập lại.")
            continue
        break

    while True:
        try:
            quantity = int(input("Nhập số lượng tồn kho: "))
            if quantity <= 0:
                print("Lỗi: Số lượng phải là số nguyên lớn hơn 0!")
                continue
            break
        except ValueError:
            print("Lỗi: Định dạng không hợp lệ! Số lượng phải là số nguyên.")

    new_item = {
        'id': item_id,
        'name': name,
        'quantity': quantity
    }
    inventory_list.append(new_item)
    print("-> Thêm hàng hóa vào kho thành công!")

def update_quantity(inventory_list):
    print("\n" + "="*12 + " CẬP NHẬT SỐ LƯỢNG TỒN KHO " + "="*12)
    search_id = input("Nhập vào ID hàng hóa cần thay đổi số lượng: ").strip()
    found_item = None
    for item in inventory_list:
        if item['id'].upper() == search_id.upper():
            found_item = item
            break
            
    if found_item is not None:
        print(f"Tìm thấy mặt hàng: {found_item['name']} (Số lượng hiện tại: {found_item['quantity']})")
        while True:
            try:
                new_quantity = int(input("Nhập số lượng mới: "))
                if new_quantity <= 0:
                    print("Lỗi: Số lượng phải là số nguyên lớn hơn 0!")
                    continue
                break
            except ValueError:
                print("Lỗi: Vui lòng nhập một số nguyên hợp lệ.")
                
        found_item['quantity'] = new_quantity
        print("-> Cập nhật số lượng thành công!")
    else:
        print(f"-> Không tìm thấy hàng hóa có mã [{search_id}]!")

def main():
    while True:
        print("\n" + "*" * 45)
        print("      HỆ THỐNG QUẢN LÝ KHO HÀNG TẠP HÓA     ")
        print("*" * 45)
        print("1. Xem danh sách hàng tồn kho")
        print("2. Nhập thêm hàng hóa mới")
        print("3. Cập nhật số lượng tồn kho")
        print("4. Thoát chương trình")
        print("*" * 45)
        
        choice = input("Mời bạn chọn chức năng (1-4): ").strip()
        
        if choice == '1':
            show_inventory(inventory)
        elif choice == '2':
            add_item(inventory)
        elif choice == '3':
            update_quantity(inventory)
        elif choice == '4':
            print("\nĐang đóng hệ thống... Cảm ơn bạn đã sử dụng chương trình!")
            break
        else:
            print("Lựa chọn không hợp lệ! Vui lòng nhập từ 1 đến 4.")

if __name__ == "__main__":
    main()