import pytest


@pytest.mark.unit
@pytest.mark.django_db
class TestAnalyticsViews:
    def test_analytics_accessible_for_employee(self, client, employee_user):
        client.force_login(employee_user)
        response = client.get('/analytics/')
        assert response.status_code == 200

    def test_analytics_forbidden_for_client(self, authenticated_client):
        response = authenticated_client.get('/analytics/')
        assert response.status_code in (403, 302)