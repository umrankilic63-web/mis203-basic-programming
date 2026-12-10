
CATEGORIES = ("coffee", "tea", "food")


class MenuItem:
    def __init__(self, code, name, category, price, stock):
        self.code = code.upper()
        self.name = name
        self.category = category
        self.price = float(price)
        self.stock = int(stock)

    def can_sell(self, quantity):
        return quantity >= 1 and quantity <= self.stock

    def sell(self, quantity):
        if not self.can_sell(quantity):
            return False
        self.stock -= quantity
        return True

    def to_line(self):
        return f"{self.code}|{self.name}|{self.category}|{self.price:.2f}|{self.stock}"

    def __str__(self):
        return (
            f"{self.code:<4}  {self.name:<14} {self.category:<8} "
            f"{self.price:>7.2f} TRY   stock: {self.stock}"
        )


class Order:
    def __init__(self, order_id, customer):
        self.order_id = order_id
        self.customer = customer
        self.lines = []

    def add(self, item, quantity):
        if not item.sell(quantity):
            return False

        line_total = item.price * quantity
        self.lines.append((item.code, item.name, quantity, line_total))
        return True

    def subtotal(self):
        return sum(line[3] for line in self.lines)

    def discount(self):
        if self.subtotal() >= 300:
            return self.subtotal() * 0.10
        return 0.0

    def total(self):
        return self.subtotal() - self.discount()

    def to_line(self):
        item_parts = []

        for code, name, quantity, line_total in self.lines:
            found = False

            for index, (saved_code, saved_quantity) in enumerate(item_parts):
                if saved_code == code:
                    item_parts[index] = (saved_code, saved_quantity + quantity)
                    found = True
                    break

            if not found:
                item_parts.append((code, quantity))

        items_text = ",".join(
            f"{code}:{quantity}" for code, quantity in item_parts
        )

        return (
            f"{self.order_id}|{self.customer}|{items_text}|"
            f"{self.total():.2f}"
        )

    def receipt(self):
        lines = [f"--- Order {self.order_id}: {self.customer} ---"]

        for code, name, quantity, line_total in self.lines:
            lines.append(
                f"{quantity} x {name:<16} {line_total:>7.2f} TRY"
            )

        lines.append(f"Subtotal: {self.subtotal():.2f} TRY")
        lines.append(f"Discount: {self.discount():.2f} TRY")
        lines.append(f"Total: {self.total():.2f} TRY")

        return "\n".join(lines)
