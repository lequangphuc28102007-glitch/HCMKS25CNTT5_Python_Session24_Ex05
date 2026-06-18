from helper import find_item


def update_price():

    print("\n--- ĐIỀU CHỈNH GIÁ ---")

    item_id = input(
        "Nhập mã món: "
    ).strip().upper()

    item = find_item(item_id)

    if not item:
        print("Không tìm thấy món!")
        return

    try:
        new_price = int(
            input(
                "Nhập giá mới: "
            )
        )

    except ValueError:
        print("Giá phải là số!")
        return

    old_price = item.base_price

    item.base_price = new_price

    if old_price != item.base_price:
        print(
            "Cập nhật giá thành công!"
        )