# === Stage 79: Add a final self-check command that runs validations and demo operations ===
# Project: PartsBin
def self_check(parts, suppliers, demo=True):
    if not isinstance(parts, list) or not all(p in suppliers for p in parts):
        raise ValueError("Invalid parts or suppliers data.")
    print("PartsBin self-check: starting validations.")

    total = sum(p["quantity"] for p in parts)
    print(f"Total quantity across all bins: {total}")

    low = [p["name"] for p in parts if p["quantity"] <= p["reorder_point"]]
    print(f"Items at or below reorder point: {low or 'none'}")

    out_of_stock = [p["name"] for p in parts if p["quantity"] == 0]
    if out_of_stock:
        print(f"Out of stock: {out_of_stock}")

    if demo:
        for name in low:
            print(f"Demo: marking '{name}' as ordered.")
        print("Demo run complete.")

    print("Self-check finished successfully.")
