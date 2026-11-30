import pytest
from django.contrib.auth import get_user_model
from main.models import Product, Manufacturer, ProductType

User = get_user_model()


@pytest.fixture
def client_user(db):
    return User.objects.create_user(
        username="client1", password="pass1234", is_client=True
    )


@pytest.fixture
def employee_user(db):
    return User.objects.create_user(
        username="emp1", password="pass1234", is_employee=True
    )


@pytest.fixture
def product(db):
    m = Manufacturer.objects.create(name="BMW")
    t = ProductType.objects.create(name="автомобили")
    return Product.objects.create(
        name="BMW X5",
        price=5_000_000,
        manufacturer=m,
        product_type=t,
    )