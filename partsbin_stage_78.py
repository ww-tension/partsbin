# === Stage 78: Refactor one large function into smaller helpers while preserving behavior ===
# Project: PartsBin
def parse_inventory_line(line):
    parts = line.split(',')
    if len(parts) < 3:
        raise ValueError('Invalid inventory line format')
    return parts[0].strip(), float(parts[1]), float(parts[2]), parts[3].strip() if len(parts) > 3 else None

def total_quantity(inventory):
    return sum(item[1] for item in inventory.values())

def total_reorder_amount(inventory):
    return sum(item[1] * item[2] for item in inventory.values())

def items_below_reorder(inventory):
    return [name for name, qty, reorder in inventory.values() if qty < reorder]

def find_supplier(inventory, part_name):
    for name, qty, reorder, supplier in inventory.values():
        if name == part_name:
            return supplier
    return None

def report_status(inventory):
    lines = ['PartsBin Inventory Status', '=' * 20]
    for name, qty, reorder, supplier in inventory.values():
        status = 'OK' if qty >= reorder else 'REORDER'
        lines.append(f'{name}: {qty} (reorder at {reorder}) [{supplier}] - {status}')
    return '\n'.join(lines)

if __name__ == '__main__':
    sample = {'Bolt': 50, 'Nail': 10, 'Hammer': 2, 'Wrench': 8}
    print(report_status(sample))
