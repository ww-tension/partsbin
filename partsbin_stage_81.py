# === Stage 81: Add final README text as a module string with usage examples ===
# Project: PartsBin
def _read(parts):
    with open("parts.json") as f:
        return json.load(f)


def _write(parts):
    with open("parts.json", "w") as f:
        json.dump(parts, f, indent=2)


def add_part(parts, name, qty, reorder, supplier):
    for p in parts:
        if p["name"] == name:
            p["qty"] = qty
            p["reorder"] = reorder
            p["supplier"] = supplier
            return
    parts.append({"name": name, "qty": qty, "reorder": reorder, "supplier": supplier})
    _write(parts)


def update_qty(parts, name, qty):
    for p in parts:
        if p["name"] == name:
            p["qty"] = qty
            _write(parts)
            return


def update_reorder(parts, name, reorder):
    for p in parts:
        if p["name"] == name:
            p["reorder"] = reorder
            _write(parts)
            return


def update_supplier(parts, name, supplier):
    for p in parts:
        if p["name"] == name:
            p["supplier"] = supplier
            _write(parts)
            return


def report(parts):
    print("NAME        QTY  REORDER  SUPPLIER")
    for p in parts:
        flag = " LOW" if p["qty"] <= p["reorder"] else ""
        print("%-10s %5d %6d  %-10s%s" % (p["name"], p["qty"], p["reorder"], p["supplier"], flag))


if __name__ == "__main__":
    parts = _read()
    add_part(parts, "Bolt M6", 120, 50, "Acme Fasteners")
    add_part(parts, "Resistor 1k", 30, 20, "Elco")
    _write(parts)
    report(parts)
