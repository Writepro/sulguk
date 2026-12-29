import pytest

from sulguk import transform_html


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("50", "🟦🟦🟦🟦🟦⬜⬜⬜⬜⬜"),
        ("52", "🟦🟦🟦🟦🟦⬜⬜⬜⬜⬜"),
        ("55", "🟦🟦🟦🟦🟦🟩⬜⬜⬜⬜"),
        ("58", "🟦🟦🟦🟦🟦🟦⬜⬜⬜⬜"),
        ("100", "🟦🟦🟦🟦🟦🟦🟦🟦🟦🟦"),
    ],
)
def test_progress(value, expected):
    result = transform_html(f'<progress value="{value}" max="100"></progress>')

    assert result.text == expected


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("3", "🟩🟩🟩⬜⬜⬜"),
        ("3.5", "🟩🟩🟩🟨⬜⬜"),
    ],
)
def test_meter(value, expected):
    result = transform_html(f'<meter value="{value}" max="6"></meter>')

    assert result.text == expected
