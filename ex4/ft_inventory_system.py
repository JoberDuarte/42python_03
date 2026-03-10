import sys

if __name__ == "__main__":

    inventory = {}

    for arg in sys.argv[1:]:
        name, qty = arg.split(":")
        inventory[name] = int(qty)

    print("=== Inventory System Analysis ===")

    total_items = sum(inventory.values())
    print(f"Total items in inventory: {total_items}")

    print(f"Unique item types: {len(inventory)}")

    print("\n=== Current Inventory ===")

    for item, qty in inventory.items():
        percent = (qty / total_items) * 100
        print(f"{item}: {qty} units ({percent:.1f}%)")

    print("\n=== Inventory Statistics ===")

    most = max(inventory, key=inventory.get)
    least = min(inventory, key=inventory.get)

    print(f"Most abundant: {most} ({inventory[most]} units)")
    print(f"Least abundant: {most} ({inventory[least]} units)")

    categories = {"Moderate": {}, "Scarce": {}}

    for item, qty in inventory.items():
        if qty >= 5:
            categories["Moderate"][item] = qty
        else:
            categories["Scarce"][item] = qty

    print("\n=== Item Categories ===")
    print(f"Moderate: {categories["Moderate"]}")
    print(f"Scarce: {categories["Scarce"]}")

    restock = [item for item, qty in inventory.items() if qty <= 1]

    print("\n=== Management Suggestions ===")
    print("Restock needed:", ", ".join(restock))

    print("\n=== Dictionary Properties Demo ===")
    print("Dictionary keys:", ", ".join(inventory.keys()))
    print("Dictionary values:", ", ".join(str(v) for v in inventory.values()))
    print("Sample lookup- 'sword' in inventory:", "sword" in inventory)
