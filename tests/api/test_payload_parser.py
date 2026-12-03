from utils.payload_parser import (
    load_json_file,
    get_delivered_order_ids,
    calculate_delivered_revenue,
)


def test_parse_delivered_orders():
    payload = load_json_file("data/sample_orders.json")

    delivered_ids = get_delivered_order_ids(payload)
    total_spend = calculate_delivered_revenue(payload)

    assert payload["customer"]["tier"] == "GOLD"
    assert delivered_ids == ["ORD-101", "ORD-103"]
    # ORD-101 (1200 + 2*45 = 1290) + ORD-103 (150) = 1440.00
    assert total_spend == 1440.00
