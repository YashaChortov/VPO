import pytest
from rest_framework.test import APIClient
from main.models import Order


@pytest.mark.django_db
def test_order_full_lifecycle(client_user, employee_user, product):
    """Новый → Подтверждён → Оплачен → Доставлен"""
    api = APIClient()

    api.force_authenticate(client_user)
    r = api.post("/api/orders/", {"product": product.id, "quantity": 1})
    assert r.status_code == 201
    order_id = r.data["id"]
    order = Order.objects.get(id=order_id)
    assert order.status == "new"

    api.force_authenticate(employee_user)
    r = api.patch(f"/api/orders/{order_id}/", {"status": "confirmed"})
    assert r.status_code == 200
    order.refresh_from_db()
    assert order.status == "confirmed"

    r = api.patch(f"/api/orders/{order_id}/", {"status": "paid"})
    order.refresh_from_db()
    assert order.status == "paid"

    r = api.patch(f"/api/orders/{order_id}/", {"status": "delivered"})
    order.refresh_from_db()
    assert order.status == "delivered"


@pytest.mark.django_db
def test_cannot_deliver_unpaid_order(client_user, employee_user, product):
    api = APIClient()
    api.force_authenticate(client_user)
    o = Order.objects.create(client=client_user, product=product, quantity=1)
    api.force_authenticate(employee_user)
    r = api.patch(f"/api/orders/{o.id}/", {"status": "delivered"})
    assert r.status_code in (400, 403)