from helper import display_menu

from menu_service import view_menu
from add_item import add_item
from status_service import update_status
from price_service import update_price
from charge_service import (
    update_service_charge
)


def main():

    while True:

        display_menu()

        choice = input(
            "Chọn chức năng (1-6): "
        ).strip()

        match choice:

            case "1":
                view_menu()

            case "2":
                add_item()

            case "3":
                update_status()

            case "4":
                update_price()

            case "5":
                update_service_charge()

            case "6":
                print(
                    "\nCảm ơn bạn đã sử dụng "
                    "hệ thống Rikkei Coffee!"
                )
                break

            case _:
                print(
                    "Lựa chọn không hợp lệ!"
                )


if __name__ == "__main__":
    main()