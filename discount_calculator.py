import tkinter as tk
from tkinter import ttk, messagebox


def calculate_final_total(price: float, discount_rate: float, quantity: int) -> float:
    subtotal = price * quantity
    discount_amount = subtotal * (discount_rate / 100)
    return subtotal - discount_amount


def parse_float(value: str, field: str) -> float:
    try:
        number = float(value)
    except ValueError:
        raise ValueError(f"{field} must be a number.")
    if number < 0:
        raise ValueError(f"{field} must be 0 or greater.")
    return number


def parse_int(value: str, field: str) -> int:
    try:
        number = int(value)
    except ValueError:
        raise ValueError(f"{field} must be a whole number.")
    if number <= 0:
        raise ValueError(f"{field} must be greater than 0.")
    return number


def build_app() -> tk.Tk:
    root = tk.Tk()
    root.title("Discount Calculator")
    root.geometry("420x360")
    root.resizable(False, False)

    container = ttk.Frame(root, padding=20)
    container.pack(fill=tk.BOTH, expand=True)

    title = ttk.Label(container, text="Discount Calculator", font=("Segoe UI", 16, "bold"))
    title.pack(anchor="center")

    form = ttk.Frame(container, padding=(0, 16, 0, 12))
    form.pack(fill=tk.X)

    ttk.Label(form, text="Unit Price").grid(row=0, column=0, sticky="w", pady=6)
    price_entry = ttk.Entry(form)
    price_entry.grid(row=0, column=1, sticky="ew", pady=6)

    ttk.Label(form, text="Discount Rate (%)").grid(row=1, column=0, sticky="w", pady=6)
    discount_entry = ttk.Entry(form)
    discount_entry.grid(row=1, column=1, sticky="ew", pady=6)

    ttk.Label(form, text="Quantity").grid(row=2, column=0, sticky="w", pady=6)
    quantity_entry = ttk.Entry(form)
    quantity_entry.grid(row=2, column=1, sticky="ew", pady=6)

    form.columnconfigure(1, weight=1)

    result_var = tk.StringVar(value="Final total: $0.00")
    result_label = ttk.Label(container, textvariable=result_var, font=("Segoe UI", 12))
    result_label.pack(anchor="center", pady=(8, 12))

    button_row = ttk.Frame(container)
    button_row.pack(fill=tk.X, pady=(4, 0))

    def on_calculate() -> None:
        try:
            unit_price = parse_float(price_entry.get().strip(), "Unit price")
            discount_rate = parse_float(discount_entry.get().strip(), "Discount rate")
            if discount_rate > 100:
                raise ValueError("Discount rate must be between 0 and 100.")
            quantity = parse_int(quantity_entry.get().strip(), "Quantity")
        except ValueError as exc:
            messagebox.showerror("Invalid input", str(exc))
            return

        total = calculate_final_total(unit_price, discount_rate, quantity)
        result_var.set(f"Final total: Rp.{total:,.2f}")

    def on_clear() -> None:
        price_entry.delete(0, tk.END)
        discount_entry.delete(0, tk.END)
        quantity_entry.delete(0, tk.END)
        result_var.set("Final total: Rp. 0.00")

    calculate_button = ttk.Button(button_row, text="Calculate", command=on_calculate)
    calculate_button.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 8))

    clear_button = ttk.Button(button_row, text="Clear", command=on_clear)
    clear_button.pack(side=tk.LEFT, expand=True, fill=tk.X)

    price_entry.focus()

    return root


if __name__ == "__main__":
    app = build_app()
    app.mainloop()
