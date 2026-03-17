import numpy as np

from fury.ui import ListBox2D


def test_listbox2d_initial_selection_empty():
    lb = ListBox2D(values=["A", "B", "C"], size=(200, 200))
    assert lb.selected == []


def test_listbox2d_single_select():
    lb = ListBox2D(values=["A", "B", "C"], size=(200, 200), multiselection=False)
    lb.update()
    lb.select(lb.slots[0])
    assert lb.selected == ["A"]
    lb.select(lb.slots[1])
    assert lb.selected == ["B"]


def test_listbox2d_multi_select_toggle():
    lb = ListBox2D(values=["A", "B", "C"], size=(200, 200), multiselection=True)
    lb.update()
    lb.select(lb.slots[0], multiselect=True)
    assert lb.selected == ["A"]
    lb.select(lb.slots[1], multiselect=True)
    assert lb.selected == ["A", "B"]
    lb.select(lb.slots[0], multiselect=True)
    assert lb.selected == ["B"]


def test_listbox2d_range_select():
    values = ["A", "B", "C", "D", "E"]
    lb = ListBox2D(values=values, size=(200, 200), multiselection=True)
    lb.update()
    lb.select(lb.slots[0])
    assert lb.selected == ["A"]
    # select "D" with range from last selection ("A")
    lb.view_offset = 0
    lb.update()
    # Force slot element to "D" (4th item)
    lb.select(lb.slots[3], range_select=True)
    assert lb.selected == ["A", "B", "C", "D"]


def test_listbox2d_scrollbar_hidden_when_not_needed():
    lb = ListBox2D(values=["A", "B"], size=(200, 300))
    assert lb.nb_slots >= 1
    # if all values fit, scrollbar is hidden and height set to 0
    if len(lb.values) <= lb.nb_slots:
        assert lb.scroll_bar.height == 0

