from safety import content_equivalent, semantic_model_signature


def leaf_text(text, style=None):
    return {"model": {"type": "text", "text": text, "style": style or {}}}


def leaf_image(src):
    return {"model": {"type": "image", "src": src, "style": {}}}


def leaf_shape(style=None):
    return {"model": {"type": "shape", "style": style or {}}}


def wrapper(children):
    return {"model": {"type": "group", "items": children}}


def test_semantic_signature_ignores_wrapper_regrouping():
    leaves = [leaf_text("<p>第一段</p>"), leaf_image("//img.example/a.png"),
              leaf_text("<p><strong>1</strong></p>"), leaf_shape({"height": "3px"})]
    # 真实 DOM 快照同时包含 wrapper group 与叶子 cell；wrapper 位置/分组
    # 变化不应改变语义签名。
    wrapped_flat = [wrapper([]), *leaves]
    assert semantic_model_signature(leaves) == semantic_model_signature(wrapped_flat)
    assert semantic_model_signature(leaves + [leaf_text("<p><br></p>")]) == semantic_model_signature(leaves)


def test_semantic_signature_detects_text_style_and_image_order():
    base = [leaf_text("<p>正文</p>", {"textAlign": "left"}),
            leaf_image("//img.example/a.png"), leaf_image("//img.example/b.png")]
    changed_text = [leaf_text("<p>正文</p>", {"textAlign": "center"}),
                    leaf_image("//img.example/a.png"), leaf_image("//img.example/b.png")]
    reordered = [leaf_text("<p>正文</p>", {"textAlign": "left"}),
                 leaf_image("//img.example/b.png"), leaf_image("//img.example/a.png")]
    assert semantic_model_signature(base) != semantic_model_signature(changed_text)
    assert semantic_model_signature(base) != semantic_model_signature(reordered)


def test_semantic_signature_treats_protocol_relative_and_https_images_as_same():
    protocol_relative = [leaf_image("//img.example/a.png")]
    https = [leaf_image("https://img.example/a.png")]
    assert semantic_model_signature(protocol_relative) == semantic_model_signature(https)
    # Query strings are still stripped for both forms.
    assert semantic_model_signature(
        [leaf_image("//img.example/a.png?x-oss-process=style/xmwebp")]
    ) == semantic_model_signature(protocol_relative)
    assert semantic_model_signature(https) != semantic_model_signature(
        [leaf_image("https://img.example/b.png")]
    )


def test_content_equivalent_accepts_save_normalization_with_same_semantics():
    baseline = {
        "modelHash": "before-normalization",
        "semanticSignature": "same-semantic-signature",
        "cellDigests": ["a", "b"],
        "cellEmpty": [False, False],
    }
    normalized = {
        "modelHash": "after-normalization",
        "semanticSignature": "same-semantic-signature",
        "cellDigests": ["a", "b", "c"],
        "cellEmpty": [False, False, True],
    }
    assert content_equivalent(baseline, normalized) is True

    changed = {**normalized, "semanticSignature": "different-content"}
    assert content_equivalent(baseline, changed) is False
