import pytest

from sulguk import transform_html


@pytest.mark.parametrize(
    "tag",
    ["script", "style", "template", "noscript", "title"],
)
def test_content_is_ignored(tag):
    result = transform_html(f"<p>a<{tag}>hidden</{tag}> b</p>")

    assert result.text == "a b\n\n"
    assert result.entities == []


@pytest.mark.parametrize("tag", ["meta", "link"])
def test_empty_tag_is_ignored(tag):
    result = transform_html(f"<p>a<{tag}> b</p>")

    assert result.text == "a b\n\n"
    assert result.entities == []


def test_head_is_ignored():
    result = transform_html(
        "<html><head><title>t</title><style>p {}</style></head>"
        "<body><p>a</p></body></html>",
    )

    assert result.text == "a\n\n"
    assert result.entities == []


@pytest.mark.parametrize(
    "html",
    [
        '<p>a</p><noscript><iframe src="https://e.com"></iframe></noscript>',
        "<p>a</p><template><table><tr><td>x</td></tr></table></template>",
        '<head><base href="https://e.com"></head><p>a</p>',
    ],
)
def test_unsupported_tag_in_ignored_tag(html):
    result = transform_html(html)

    assert result.text == "a\n\n"
    assert result.entities == []


def test_unsupported_tag_after_ignored_tag():
    with pytest.raises(ValueError, match="Unsupported tag: iframe"):
        transform_html("<template>a</template><iframe></iframe>")
