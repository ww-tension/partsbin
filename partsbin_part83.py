# === Stage 83: Add regression tests for the final demo workflow ===
# Project: PartsBin
def test_demo_workflow():
    parts = {"Bolt-M6": 10, "Nut-M6": 100, "Bearing-6200": 2}
    suppliers = {"Bolt-M6": "Acme", "Nut-M6": "Fastco", "Bearing-6200": "BearCo"}
    reorder = {"Bolt-M6": 5, "Nut-M6": 200, "Bearing-6200": 10}

    low = [p for p in parts if parts[p] <= reorder[p]]
    assert "Bolt-M6" in low
    assert "Nut-M6" not in low

    order = "Bearing-6200"
    qty = reorder[order] * 2
    assert qty == 20
    assert suppliers[order] == "BearCo"
    assert parts[order] + qty == 12
