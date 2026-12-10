
from pathlib import Path

from cafe import CATEGORIES, MenuItem


DATA = Path(__file__).resolve().parent / "data"
MENU_FILE = DATA / "menu.txt"
ORDERS_FILE = DATA / "orders.txt"
REPORT_FILE = DATA / "report.txt"


def load_menu():
    menu = {}

    with MENU_FILE.open("r", encoding="utf-8") as file:
        for line_number, raw_line in enumerate(file, start=1):
            line = raw_line.rstrip("\n\r")
            parts = line.split("|")

            try:
                if len(parts) != 5:
                    raise ValueError

                code, name, category, price_text, stock_text = parts

                code = code.strip().upper()
                name = name.strip()
                category = category.strip().lower()
                price = float(price_text)
                stock = int(stock_text)

                if not code or not name or category not in CATEGORIES:
                    raise ValueError

                if price < 0 or stock < 0:
                    raise ValueError

                menu[code] = MenuItem(
                    code, name, category, price, stock
                )

            except (ValueError, TypeError):
                print(f"Skipped line {line_number}: {line}")

    return menu


def save_menu(menu):
    DATA.mkdir(parents=True, exist_ok=True)

    with MENU_FILE.open("w", encoding="utf-8") as file:
        for item in menu.values():
            file.write(item.to_line() + "\n")


def append_order(order):
    DATA.mkdir(parents=True, exist_ok=True)

    with ORDERS_FILE.open("a", encoding="utf-8") as file:
        file.write(order.to_line() + "\n")


def load_orders():
    orders = []

    if not ORDERS_FILE.exists():
        return orders

    with ORDERS_FILE.open("r", encoding="utf-8") as file:
        for raw_line in file:
            parts = raw_line.rstrip("\n\r").split("|")

            if len(parts) != 4:
                continue

            try:
                order_id = int(parts[0])
                customer = parts[1]
                items = {}

                if parts[2].strip():
                    for pair in parts[2].split(","):
                        code, quantity_text = pair.split(":")
                        code = code.upper()
                        quantity = int(quantity_text)

                        if quantity < 1:
                            raise ValueError

                        items[code] = items.get(code, 0) + quantity

                total = float(parts[3])

                orders.append((order_id, customer, items, total))

            except (ValueError, TypeError):
                continue

    return orders


def write_report(lines):
    DATA.mkdir(parents=True, exist_ok=True)

    with REPORT_FILE.open("w", encoding="utf-8") as file:
        for line in lines:
            file.write(str(line) + "\n")
