import types

from bridge import Bridge


def _image(path, src, x=10, y=10, w=100, h=100):
    return {"path": path, "src": src, "x": x, "y": y, "w": w, "h": h}


def test_images_added_keeps_nested_slot_and_ignores_shifted_body_image():
    prefix = "_$.pages:0.layers:0.comps:"
    before = {
        "images": [
            _image(prefix + "0.img1", "//img.example/a.png"),
            _image(prefix + "1.img1", "//img.example/b.png"),
            _image(prefix + "2.img1", "//img.example/c.png"),
        ]
    }
    after = {
        "images": [
            _image(prefix + "0.img1", "//img.example/a.png"),
            _image(prefix + "1.img1", "//img.example/b.png"),
            _image(prefix + "5.col2:0.img1", "//img.example/icon.png"),
            _image(prefix + "6.img1", "//img.example/c.png"),
        ]
    }
    dummy = types.SimpleNamespace(
        _image_base_src=Bridge._image_base_src,
    )
    added = Bridge._images_added(dummy, before, after)
    assert [item["path"] for item in added] == [prefix + "5.col2:0.img1"]


def test_template_image_url_is_normalized_to_protocol_relative():
    assert Bridge._template_image_src("https://img.xiumi.us/a.png") == "//img.xiumi.us/a.png"
    assert Bridge._template_image_src("http://img.xiumi.us/a.png") == "//img.xiumi.us/a.png"
    assert Bridge._template_image_src("//img.xiumi.us/a.png") == "//img.xiumi.us/a.png"
    assert Bridge._template_image_src("data:image/png;base64,abc") == "data:image/png;base64,abc"


def test_image_base_src_normalizes_protocol_and_strips_query():
    assert Bridge._image_base_src({"src": "//img.xiumi.us/a.png?x=1"}) == "https://img.xiumi.us/a.png"
    assert Bridge._image_base_src({"src": "https://img.xiumi.us/a.png?x=1"}) == "https://img.xiumi.us/a.png"
