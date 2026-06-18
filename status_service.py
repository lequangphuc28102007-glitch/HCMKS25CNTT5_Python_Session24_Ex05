from helper import find_item


def update_status():

    print("\n--- CẬP NHẬT TRẠNG THÁI ---")

    item_id = input(
        "Nhập mã món: "
    ).strip().upper()

    item = find_item(item_id)

    if not item:
        print("Không tìm thấy món!")
        return

    item.toggle_availability()

    status = (
        "ĐANG BÁN"
        if item.is_available
        else "HẾT HÀNG"
    )

    print(
        f"Đã cập nhật "
        f"{item.item_name} thành "
        f"{status}"
    )