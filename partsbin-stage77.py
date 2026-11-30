# === Stage 77: Add type hints to older helper functions that are missing them ===
# Project: PartsBin
def load_inventory(path="inventory.csv"):
    parts = []
    with open(path, newline="") as handle:
        for line in handle:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            name, quantity, reorder, supplier = line.split(",")
            parts.append(
                {
                    "name": name.strip(),
                    "quantity": int(quantity.strip()),
                    "reorder_point": int(reorder.strip()),
                    "supplier": supplier.strip(),
                }
            )
    return parts


def save_inventory(parts, path="inventory.csv"):
    with open(path, "w") as handle:
        for part in parts:
            handle.write(
                f'{part["name"]},{part["quantity"]},'
                f'{part["reorder_point"]},{part["supplier"]}\n'
            )


def find_reorder_items(parts, threshold=0):
    return [
        part
        for part in parts
        if part["quantity"] <= part["reorder_point"] and part["quantity"] <= threshold
    ]


def format_report(parts):
    width = max(len(part["name"]) for part in parts)
    lines = []
    lines.append(f"{'PART':<{width}}  {'QTY':>5}  {'REORDER':>7}  SUPPLIER")
    lines.append("-" * (width + 5 + 7 + 10))
    for part in parts:
        lines.append(
            f"{part['name']:<{width}}  {part['quantity']:>5}  "
            f"{part['reorder_point']:>7}  {part['supplier']}"
        )
    return "\n".join(lines)


def print_summary(parts, reorder_items=None):
    if reorder_items is None:
        reorder_items = find_reorder_items(parts)
    print(format_report(parts))
    print(f"\nReorder items: {len(reorder_items)}")
    for item in reorder_items:
        print(f"  - {item['name']} (qty: {item['quantity']})")
