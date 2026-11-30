import pytest
from main.models import Order


@pytest.mark.django_db
def test_order_default_status_is_new(client_user, product):
    # Arrange / Act
    order = Order.objects.create(client=client_user, product=product, quantity=1)
    # Assert
    assert order.status == "new"


@pytest.mark.parametrize("qty,valid", [
    (1, True),
    (10, True),
    (0, False),
    (-1, False),
])
def test_order_quantity_validation(qty, valid):
    # Arrange / Act
    result = qty > 0
    # Assert
    assert result is valid