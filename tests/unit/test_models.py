import pytest


@pytest.mark.unit
@pytest.mark.django_db
class TestProductModel:
    def test_product_str_returns_name(self, sample_product):
        assert str(sample_product) == 'Test Car Model'

    def test_product_price_positive(self, sample_product):
        assert sample_product.price > 0

    def test_product_creation_without_name_fails(self, db):
        from django.db import IntegrityError
        from main.models import Product
        with pytest.raises(IntegrityError):
            Product.objects.create(price=100)


@pytest.mark.unit
@pytest.mark.django_db
class TestOrderModel:
    def test_order_created_for_client(self, sample_product, user_client):
        from main.models import Client, Order
        client_obj, _ = Client.objects.get_or_create(user=user_client)
        order = Order.objects.create(client=client_obj, product=sample_product)
        assert order.id is not None
        assert order.product == sample_product

    def test_order_str_contains_product(self, sample_product, user_client):
        from main.models import Client, Order
        client_obj, _ = Client.objects.get_or_create(user=user_client)
        order = Order.objects.create(client=client_obj, product=sample_product)
        assert str(sample_product) in str(order)