# === Stage 82: Add an end-to-end demo function that prints a complete walkthrough ===
# Project: PartsBin
def demo():
    print("=== PartsBin End-to-End Demo ===")
    parts = [
        ("Screw M4", 120, 30, "Fastener Co"),
        ("Bolt M6", 45, 20, "Hardware Plus"),
        ("Resistor 10k", 8, 15, "ElectroSupply"),
        ("Wire Spool", 3, 5, "WireWorld"),
    ]
    for name, qty, min_qty, supplier in parts:
        status = "REORDER" if qty <= min_qty else "OK"
        print(f"{name}: {qty} units (min {min_qty}) from {supplier} [{status}]")
    reorder = [n for n, q, m, s in parts if q <= m]
    print("Items needing reorder:", ", ".join(reorder) if reorder else "None")
    print("Demo complete.")
