def read_positive_float(prompt: str) -> float:
    while True:
        value = input(prompt).strip()
        try:
            number = float(value)
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if number < 0:
            print("Value must be 0 or greater.")
            continue

        return number

def read_discount_rate(prompt: str) -> float:
    while True:
        rate = read_positive_float(prompt)
        if rate > 100:
            print("Discount rate must be between 0 and 100.")
            continue
        return rate

def read_positive_int(prompt: str) -> int:
    while True:
        value = input(prompt).strip()
        try:
            number = int(value)
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        if number <= 0:
            print("Quantity must be greater than 0.")
            continue

        return number


def calculate_final_total(price: float, discount_rate: float, quantity: int) -> float:
    subtotal = price * quantity
    discount_amount = subtotal * (discount_rate / 100)
    return subtotal - discount_amount


def main() -> None:
    print("Discount Calculator")
    print("-" * 20)

    unit_price = read_positive_float("Enter unit price: ")
    discount_rate = read_discount_rate("Enter discount rate (%): ")
    quantity = read_positive_int("Enter quantity: ")

    final_total = calculate_final_total(unit_price, discount_rate, quantity)

    print("\nResult")
    print("-" * 20)
    print(f"Unit price      : ${unit_price:,.2f}")
    print(f"Discount rate   : {discount_rate:.2f}%")
    print(f"Quantity        : {quantity}")
    print(f"Final total     : ${final_total:,.2f}")


if __name__ == "__main__":
    main()
