from data import menu_db
from menu_item import MenuItem
from helper import find_item


def add_item():

    print("\n--- THÊM MÓN MỚI ---")

    item_id = input(
        "Nhập mã món: "
    ).strip().upper()

    if not MenuItem.is_valid_item_id(item_id):
        print("Mã món không hợp lệ!")
        return

    if find_item(item_id):
        print("Mã món đã tồn tại!")
        return

    item_name = input(
        "Nhập tên món: "
    ).strip()

    try:
        base_price = int(
            input("Nhập giá gốc: ")
        )

        if base_price <= 0:
            print("Giá phải lớn hơn 0!")
            return

    except ValueError:
        print("Giá phải là số!")
        return

    menu_db.append(
        MenuItem(
            item_id,
            item_name,
            base_price
        )
    )

    print("Thêm món mới thành công!")