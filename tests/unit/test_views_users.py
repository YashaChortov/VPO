import pytest


@pytest.mark.unit
@pytest.mark.django_db
class TestCatalogViews:
    def test_catalog_page_accessible_anonymous(self, client, sample_product):
        response = client.get('/')
        assert response.status_code == 200
        assert 'Test Car Model' in response.content.decode()

    def test_product_detail_accessible(self, client, sample_product):
        response = client.get(f'/product/{sample_product.id}/')
        assert response.status_code == 200

    def test_product_detail_404_for_nonexistent(self, client):
        response = client.get('/product/99999/')
        assert response.status_code == 404


@pytest.mark.unit
@pytest.mark.django_db
class TestAuthViews:
    def test_login_page_accessible(self, client):
        response = client.get('/login/')
        assert response.status_code == 200

    def test_register_new_client(self, client, db):
        from django.contrib.auth import get_user_model
        User = get_user_model()
        response = client.post('/register/', {
            'username': 'newuser',
            'password1': 'complexpass123',
            'password2': 'complexpass123',
            'email': 'new@test.com'
        })
        assert response.status_code == 302
        assert User.objects.filter(username='newuser').exists()

    def test_register_password_mismatch_fails(self, client, db):
        from django.contrib.auth import get_user_model
        User = get_user_model()
        response = client.post('/register/', {
            'username': 'baduser',
            'password1': 'pass123',
            'password2': 'different',
        })
        assert response.status_code == 200
        assert not User.objects.filter(username='baduser').exists()

    def test_orders_page_requires_login(self, client):
        response = client.get('/orders/')
        assert response.status_code == 302
        assert '/login/' in response.url

    def test_orders_page_accessible_after_login(self, authenticated_client):
        response = authenticated_client.get('/orders/')
        assert response.status_code == 200