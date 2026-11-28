import pytest
from src.data.explore_hcp_sheets import has_non_empty_preview
@pytest.mark.parametrize(
    ("preview", "expected"),
    [
        ([[None, None], [None, None]], False),
        ([["Year", 2020], [None, 2021]], True),
        ([[0, None], [None, None]], True),
    ],
)
def test_has_non_empty_preview(preview, expected):

    sheet = {"preview": preview}

    assert has_non_empty_preview(sheet) is expected
