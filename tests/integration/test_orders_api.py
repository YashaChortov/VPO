import pytest


@pytest.mark.integration
@pytest.mark.django_db
class TestOrdersAPI:
    def test_list_orders_unauthenticated(self, api_client):
        response = api_client.get('/api/orders/')
        assert response.status_code in (401, 403)

    def test_list_orders_authenticated(self, auth_client):
        response = auth_client.get('/api/orders/')
        assert response.status_code == 200

    def test_create_order_authenticated(self, auth_client, sample_product):
        response = auth_client.post('/api/orders/', {
            'product': sample_product.id,
            'quantity': 1
        })
        assert response.status_code == 201
        assert 'id' in response.data

    def test_create_order_unauthenticated(self, api_client, sample_product):
        response = api_client.post('/api/orders/', {
            'product': sample_product.id,
            'quantity': 1
        })
        assert response.status_code in (401, 403)

    def test_create_order_invalid_product(self, auth_client):
        response = auth_client.post('/api/orders/', {
            'product': 99999,
            'quantity': 1
        })
        assert response.status_code == 400

    def test_create_order_missing_product(self, auth_client):
        response = auth_client.post('/api/orders/', {'quantity': 1})
        assert response.status_code == 400

    def test_nonexistent_endpoint_returns_404(self, api_client):
        response = api_client.get('/api/nonexistent/')
        assert response.status_code == 404