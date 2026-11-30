import pytest
from main.models import Order


@pytest.mark.django_db
def test_order_persisted_to_db(client_user, product):
    # Arrange
    # Act
    Order.objects.create(client=client_user, product=product, quantity=2)
    # Assert
    assert Order.objects.count() == 1
    assert Order.objects.first().product.name == "BMW X5"