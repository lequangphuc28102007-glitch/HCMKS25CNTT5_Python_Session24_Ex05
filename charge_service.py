from menu_item import MenuItem


def update_service_charge():

    print(
        "\n--- CẬP NHẬT PHỤ PHÍ DỊCH VỤ ---"
    )

    print(
        f"Phụ phí hiện tại: "
        f"{MenuItem.service_charge * 100:.0f}%"
    )

    try:
        new_rate = float(
            input(
                "Nhập phụ phí mới: "
            )
        )

        if new_rate < 0:
            print(
                "Phụ phí không được âm!"
            )
            return

    except ValueError:
        print("Dữ liệu không hợp lệ!")
        return

    MenuItem.update_service_charge(
        new_rate
    )

    print(
        "Cập nhật thành công!"
    )