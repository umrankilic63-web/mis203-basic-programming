
from cafe import CATEGORIES, Order
from storage import (
    MENU_FILE,
    append_order,
    load_menu,
    load_orders,
    save_menu,
    write_report,
)


def show_menu(menu):
    for item in menu.values():
        print(item)


def make_order(menu):
    customer = input("Customer name: ").strip()

    if not customer:
        print("Customer name cannot be empty.")
        return

    previous_orders = load_orders()
    order = Order(len(previous_orders) + 1, customer)

    while True:
        code = input("Item code (or done): ").strip().upper()

        if code == "DONE":
            break

        if code not in menu:
            print("Unknown code.")
            continue

        try:
            quantity = int(input("Quantity: ").strip())
        except ValueError:
            print("Enter a whole number.")
            continue

        if quantity < 1:
            print("Quantity must be at least 1.")
            continue

        item = menu[code]

        if quantity > item.stock:
            print(f"Not enough stock. Available: {item.stock}")
            continue

        if order.add(item, quantity):
            print(f"Added: {quantity} x {item.name}")

    if not order.lines:
        print("Order cancelled (no items).")
        return

    print(order.receipt())
    append_order(order)
    save_menu(menu)


def show_history():
    orders = load_orders()

    if not orders:
        print("No orders yet.")
        return

    for order_id, customer, items, total in orders:
        item_count = sum(items.values())
        print(
            f"{order_id} | {customer} | "
            f"{item_count} items | {total:.2f} TRY"
        )


def create_report(menu):
    orders = load_orders()
    order_count = len(orders)

    revenue = sum(order[3] for order in orders)
    average = revenue / order_count if order_count else 0.0

    quantities_by_code = {}
    quantities_by_category = {
        category: 0 for category in CATEGORIES
    }

    for order_id, customer, items, total in orders:
        for code, quantity in items.items():
            quantities_by_code[code] = (
                quantities_by_code.get(code, 0) + quantity
            )

            if code in menu:
                category = menu[code].category
                quantities_by_category[category] += quantity

    if quantities_by_code:
        best_code = max(
            quantities_by_code,
            key=quantities_by_code.get
        )

        best_quantity = quantities_by_code[best_code]

        best_name = (
            menu[best_code].name
            if best_code in menu
            else best_code
        )

        best_seller_line = (
            f"Best seller: {best_name} ({best_quantity})"
        )
    else:
        best_seller_line = "Best seller: none"

    low_stock_items = [
        f"{item.name} ({item.stock})"
        for item in menu.values()
        if item.stock < 5
    ]

    low_stock_line = "Low stock: " + (
        ", ".join(low_stock_items)
        if low_stock_items
        else "none"
    )

    report_lines = [
        f"Orders: {order_count}",
        f"Revenue: {revenue:.2f} TRY",
        f"Average order: {average:.2f} TRY",
        best_seller_line,
        "Items sold by category:",
    ]

    for category in CATEGORIES:
        report_lines.append(
            f"  {category}: {quantities_by_category[category]}"
        )

    report_lines.append(low_stock_line)

    for line in report_lines:
        print(line)

    write_report(report_lines)
    print("Report saved to data/report.txt")


def main():
    if not MENU_FILE.exists():
        print("data/menu.txt not found. Create it first.")
        return

    menu = load_menu()

    print(
        f"Campus Cafe Order Desk - {len(menu)} items loaded"
    )

    while True:
        command = input(
            "\nmenu / order / history / report / quit: "
        ).strip().lower()

        if command == "menu":
            show_menu(menu)

        elif command == "order":
            make_order(menu)

        elif command == "history":
            show_history()

        elif command == "report":
            create_report(menu)

        elif command == "quit":
            print("Goodbye.")
            break

        else:
            print("Unknown command.")


if __name__ == "__main__":
    main()
