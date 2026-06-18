from data import menu_db


def view_menu():

    print("\n--- THỰC ĐƠN RIKKEI COFFEE ---")

    for index, item in enumerate(menu_db, start=1):

        status = (
            "Đang bán"
            if item.is_available
            else "Hết hàng"
        )

        print(
            f"{index}. "
            f"Mã: {item.item_id} | "
            f"Tên: {item.item_name:<20} | "
            f"Trạng thái: {status:<10} | "
            f"Giá niêm yết: "
            f"{item.calculate_selling_price():,} VNĐ"
        )