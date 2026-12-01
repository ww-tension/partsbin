# === Stage 80: Polish user-facing messages, names, and examples for consistency ===
# Project: PartsBin
def show_bin_status(name, quantity, reorder_point, supplier):
    status = "OK"
    if quantity <= 0:
        status = "OUT OF STOCK"
    elif quantity <= reorder_point:
        status = "REORDER"
    print(f"Part: {name}")
    print(f"Quantity: {quantity}")
    print(f"Reorder point: {reorder_point}")
    print(f"Supplier: {supplier}")
    print(f"Status: {status}")
    print()

if __name__ == "__main__":
    show_bin_status("Screws M4x10", 45, 20, "HardwarePlus")
    show_bin_status("Adhesive Tape", 5, 10, "SupplyCo")
