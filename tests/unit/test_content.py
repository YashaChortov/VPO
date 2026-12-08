import pytest


@pytest.mark.unit
@pytest.mark.django_db
class TestReviews:
    def test_reviews_page_accessible(self, client):
        response = client.get('/reviews/')
        assert response.status_code == 200

    def test_submit_review_authenticated(self, authenticated_client):
        response = authenticated_client.post('/reviews/', {
            'rating': 5,
            'text': 'Отличный сервис!'
        })
        assert response.status_code in (200, 302)

    def test_submit_review_invalid_rating(self, authenticated_client):
        response = authenticated_client.post('/reviews/', {
            'rating': 10,
            'text': 'Test'
        })
        assert response.status_code == 200

    def test_submit_review_unauthenticated(self, client):
        response = client.post('/reviews/', {
            'rating': 5,
            'text': 'Test'
        })
        assert response.status_code in (302, 403)