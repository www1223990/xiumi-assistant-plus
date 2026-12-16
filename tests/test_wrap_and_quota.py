import pytest

from bridge import Bridge, QUOTA_ARTICLE_COUNT_JS, WRAP_COMPONENT_CONTENT_JS


def test_art_title_alias_expands_to_real_search_terms():
    assert Bridge._template_query_terms(None, "艺术字") == [
        "文字纹理",
        "文字阴影",
        "渐变标题",
        "动态标题",
        "图片标题",
    ]
    assert Bridge._template_query_terms(None, "艺术标题")[0] == "文字纹理"
    assert "框线标题" in Bridge._template_query_terms(None, "装饰标题")


def test_template_query_terms_keep_regular_query_and_reject_empty():
    assert Bridge._template_query_terms(None, "绿色 标题") == ["绿色 标题"]
    assert Bridge._template_query_terms(None, "") == []


def test_quota_reads_angular_total_show_count():
    assert "totalShowCount" in QUOTA_ARTICLE_COUNT_JS
    assert "show-item" in QUOTA_ARTICLE_COUNT_JS


def test_wrap_requires_confirm_before_touching_page():
    with pytest.raises(ValueError, match="confirm=true"):
        Bridge.wrap_content(object(), {})


def test_wrap_model_js_replaces_slot_and_moves_component_to_source_position():
    assert "targetParent.items.splice(targetItemIndex, 1, ...sourceItems)" in WRAP_COMPONENT_CONTENT_JS
    assert "topItems.splice(insertIndex, 0, cardItem)" in WRAP_COMPONENT_CONTENT_JS
    assert "sourceKinds.some((kind) => !kind)" in WRAP_COMPONENT_CONTENT_JS
