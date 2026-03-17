"""
========
ListBox2D
========

Basic visualization for the v2 ListBox2D port.
"""

from fury import window
from fury.ui import ListBox2D

scene = window.Scene()

list_items = [
    "Option A",
    "Option B",
    "Option C",
    "Option D",
    "Option E",
    "Option F",
    "Option G",
    "Option H",
    "Option I",
    "Option J",
    "Option K",
    "Option L",
    "Option M",
    "Option N",
    "Option O",
    "Option P",
]

list_box = ListBox2D(
    values=list_items,
    position=(120, 150),
    size=(250, 300),
    multiselection=True,
    reverse_scrolling=True,
    font_size=18,
    line_spacing=1.4,
    text_color=(0.2, 0.2, 0.2),
    selected_color=(0.9, 0.6, 0.6),
    unselected_color=(0.6, 0.6, 0.6),
    background_opacity=1.0,
)


def on_list_change():
    print(f"ListBox2D selected: {list_box.selected}")


list_box.on_change = on_list_change
scene.add(list_box)

if __name__ == "__main__":
    show_m = window.ShowManager(scene=scene, size=(800, 600), title="FURY ListBox2D (v2)")
    show_m.start()

