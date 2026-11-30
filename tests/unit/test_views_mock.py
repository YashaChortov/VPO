from unittest.mock import patch
from django.test import RequestFactory
from main import views


def test_product_list_calls_orm(db):
    # Arrange
    rf = RequestFactory()
    request = rf.get("/")
    # Act
    with patch("main.views.Product.objects.all") as mock_all:
        mock_all.return_value = []
        views.product_list(request)
    # Assert
    mock_all.assert_called_once()