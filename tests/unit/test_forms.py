import pytest
from content.forms import ReviewForm


@pytest.mark.parametrize("rating,content,valid", [
    (5, "Отлично", True),
    (1, "",       True),
    (0, "x",      False),
    (6, "x",      False),
    (None, "x",   False),
])
def test_review_form_validation(rating, content, valid):
    # Arrange
    data = {"content": content}
    if rating is not None:
        data["rating"] = rating
    # Act
    form = ReviewForm(data=data)
    # Assert
    assert form.is_valid() is valid