# This file is part of pyZohoAPI, Copyright (C) Todd D. Esposito 2021.
# Distributed under the MIT License (see http://opensource.org/licenses/MIT).

# Offline: no Zoho call is made, so this needs no private test data.

from pyzohoapi.core import ZohoObjectBase
from pyzohoapi.core.collection import DottedDict


def _salesorder():
    so = ZohoObjectBase.__new__(ZohoObjectBase)
    so._id = "1"
    so._data = DottedDict({"line_items": [
        {"item_id": "a", "quantity": 1},
        {"item_id": "b", "quantity": 3},
    ]})
    return so


def test_related_list_filter_skips_before_fetching():
    fetched = []

    def target(id):
        fetched.append(id)
        return id

    so = _salesorder()
    assert list(so.IterRelatedList(target, "line_items", "item_id")) == ["a", "b"]
    fetched.clear()
    keep = lambda li: li.quantity > 1  # noqa: E731
    assert list(so.IterRelatedList(target, "line_items", "item_id", filter=keep)) == ["b"]
    assert fetched == ["b"]
    mapped = list(so.MapRelatedList(target, "line_items", "item_id", filter=keep))
    assert [m.object for m in mapped] == ["b"] and mapped[0].meta.quantity == 3
