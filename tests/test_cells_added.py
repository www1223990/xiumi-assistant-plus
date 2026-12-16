import types

from bridge import Bridge


def _cell(path, text, **style):
    return {"path": path, "text": text, "plain": text, "style": style}


def test_cells_added_ignores_shifted_body_cells_but_keeps_component_slots():
    prefix = "_$.pages:0.layers:0.comps:"
    before = {
        "cells": [
            _cell(prefix + "0.txt1", "A"),
            _cell(prefix + "1.txt1", "B"),
            _cell(prefix + "2.txt1", "C"),
        ]
    }
    after = {
        "cells": [
            _cell(prefix + "0.txt1", "A"),
            _cell(prefix + "1.txt1", "B"),
            _cell(prefix + "2.col1:0.txt1", "01"),
            _cell(prefix + "2.col2:0.txt1", "title"),
            _cell(prefix + "4.txt1", "C"),
        ]
    }
    dummy = types.SimpleNamespace(
        _cell_content_fingerprint=Bridge._cell_content_fingerprint
    )
    added = Bridge._cells_added(dummy, before, after)
    assert [item["path"] for item in added] == [
        prefix + "2.col1:0.txt1",
        prefix + "2.col2:0.txt1",
    ]


def test_cells_added_returns_only_new_body_cell_when_no_component_added():
    prefix = "_$.pages:0.layers:0.comps:"
    before = {"cells": [_cell(prefix + "0.txt1", "A")]}
    after = {
        "cells": [
            _cell(prefix + "0.txt1", "A"),
            _cell(prefix + "1.txt1", "new body"),
        ]
    }
    dummy = types.SimpleNamespace(
        _cell_content_fingerprint=Bridge._cell_content_fingerprint
    )
    added = Bridge._cells_added(dummy, before, after)
    assert [item["text"] for item in added] == ["new body"]
