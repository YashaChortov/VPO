import pytest


@pytest.fixture
def api_client():
    from rest_framework.test import APIClient
    return APIClient()


@pytest.fixture
def user_client(db):
    from django.contrib.auth import get_user_model
    User = get_user_model()
    return User.objects.create_user(
        username='testclient',
        password='testpass123',
        is_client=True
    )


@pytest.fixture
def employee_user(db):
    from django.contrib.auth import get_user_model
    User = get_user_model()
    return User.objects.create_user(
        username='employee1',
        password='pass123',
        is_employee=True
    )


@pytest.fixture
def auth_client(api_client, user_client):
    api_client.force_authenticate(user=user_client)
    return api_client


@pytest.fixture
def authenticated_client(client, user_client):
    client.force_login(user_client)
    return client


@pytest.fixture
def sample_product(db):
    from main.models import Product, Manufacturer, ProductType
    manufacturer = Manufacturer.objects.create(name='TestManufacturer')
    ptype = ProductType.objects.create(name='Car')
    return Product.objects.create(
        name='Test Car Model',
        price=1000000,
        manufacturer=manufacturer,
        product_type=ptype,
        description='Test description'
    )