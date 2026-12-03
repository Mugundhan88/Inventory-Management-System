import pytest

@pytest.mark.parametrize(
    "name, quantity, expected_valid",
    [
        ("Laptop", 4, True),
        ("Mouse", 0, True),
        ("", 3, False),
        ("Keyboard", -2, False),
    ],
)
def test_inventory_input_configurations(name, quantity, expected_valid):
    # Validate several inventory input configurations.
    valid_name = isinstance(name, str) and bool(name.strip())
    valid_quantity = type(quantity) is int and quantity >= 0
    assert (valid_name and valid_quantity) is expected_valid
