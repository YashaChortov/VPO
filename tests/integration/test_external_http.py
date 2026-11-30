import pytest
import requests
from unittest.mock import patch


@pytest.mark.django_db
def test_external_price_service_stub():
    # Arrange
    fake = {"usd_rub": 92.5}
    # Act
    with patch("requests.get") as mock_get:
        mock_get.return_value.json.return_value = fake
        mock_get.return_value.status_code = 200
        resp = requests.get("https://api.example.com/rates")
    # Assert
    assert resp.json()["usd_rub"] == 92.5
    mock_get.assert_called_once_with("https://api.example.com/rates")