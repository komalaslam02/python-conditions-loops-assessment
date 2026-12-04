"""
Smart Pharmacy Inventory and Sales System
Topic: Loops (for, range(), conditions inside loops, counters, accumulators)

Processes a number of medicines, calculates sales, remaining stock,
low-stock warnings and the total daily revenue.
"""

LOW_STOCK_LIMIT = 10  # remaining stock below this needs restocking


def get_text(prompt):
    """Ask for text until it is not empty."""
    while True:
        value = input(prompt).strip()
        if value == "":
            print("  Error: this field cannot be empty.")
        else:
            return value


def get_int(prompt, minimum):
    """Ask for a whole number that is at least `minimum`."""
    while True:
        try:
            value = int(input(prompt).strip())
        except ValueError:
            print("  Error: please enter a whole number.")
            continue
        if value < minimum:
            print(f"  Error: value must be at least {minimum}.")
        else:
            return value


def get_price(prompt):
    """Ask for a price that is greater than zero."""
    while True:
        try:
            value = float(input(prompt).strip())
        except ValueError:
            print("  Error: please enter a valid number.")
            continue
        if value <= 0:
            print("  Error: price must be greater than 0.")
        else:
            return value


def main():
    print("=" * 50)
    print("   SMART PHARMACY INVENTORY AND SALES SYSTEM")
    print("=" * 50)

    total_medicines = get_int("How many medicines do you want to process? ", 1)

    total_revenue = 0.0       # accumulator
    restock_count = 0         # counter
    restock_names = []        # names of medicines needing restock

    for number in range(1, total_medicines + 1):
        print(f"\n--- Medicine {number} of {total_medicines} ---")
        name = get_text("Medicine name: ")
        stock = get_int("Stock available: ", 0)
        price = get_price("Price per unit (Rs.): ")

        # Quantity sold must not be more than the stock
        while True:
            quantity = get_int("Quantity sold: ", 0)
            if quantity > stock:
                print(f"  Error: only {stock} units in stock. Enter a smaller quantity.")
            else:
                break

        sale_amount = quantity * price
        remaining = stock - quantity
        total_revenue += sale_amount

        print(f"Sale amount     : Rs. {sale_amount:,.2f}")
        print(f"Remaining stock : {remaining}")

        if remaining < LOW_STOCK_LIMIT:
            print(f"WARNING: Low stock for {name}! Restock needed.")
            restock_count += 1
            restock_names.append(name)

    print("\n" + "=" * 50)
    print("              FINAL DAILY REPORT")
    print("=" * 50)
    print(f"Medicines processed       : {total_medicines}")
    print(f"Total revenue             : Rs. {total_revenue:,.2f}")
    print(f"Medicines needing restock : {restock_count}")
    if restock_names:
        print(f"Restock list              : {', '.join(restock_names)}")
    print("=" * 50)


if __name__ == "__main__":
    main()
