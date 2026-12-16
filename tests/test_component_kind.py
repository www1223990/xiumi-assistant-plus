from bridge import Bridge


def test_component_kind_classifies_template_families():
    assert Bridge._component_kind("分割线 绿色 线条", ["分割线"]) == "divider"
    assert Bridge._component_kind("底纹卡片 绿色 校园", ["底纹卡片", "纯文字卡片"]) == "card"
    assert Bridge._component_kind("简约 环保 编号标题 绿色", ["编号标题", "底色标题"]) == "title"
    assert Bridge._component_kind("引导关注 绿色 校园", ["引导关注"]) == "follow"
    assert Bridge._component_kind("上下图文 绿色 校园", ["上下图文", "图文组合"]) == "layout"
    assert Bridge._component_kind("未知组件", []) == "other"
