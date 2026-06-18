from data import menu_db


def find_item(item_id):

    for item in menu_db:
        if item.item_id == item_id:
            return item

    return None


def display_menu():

    print("\n===== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE =====")
    print("1. Xem thực đơn & Giá niêm yết")
    print("2. Thêm món mới vào menu")
    print("3. Cập nhật trạng thái")
    print("4. Điều chỉnh giá gốc")
    print("5. Cập nhật phụ phí dịch vụ")
    print("6. Thoát chương trình")
    print("==================================================")