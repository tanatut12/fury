"""
======
ListBoxItem2D (v2)
======

This example shows ListBoxItem2D slots on a Panel2D (Step 1 of ListBox2D port).
Useful to verify item layout and colors. Full ListBox2D will use these items.
"""

from fury.ui import Panel2D, ListBoxItem2D
from fury.window import Scene, ShowManager

scene = Scene()

# Panel2D requires has_border=True so that .borders exists (no change in containers).
panel = Panel2D(
    size=(280, 320),
    color=(0.5, 0.5, 0.5),
    has_border=True,
    border_width=0,
)
# --- Configure item layout here ---
slot_h = 36  # item row height (pixels)
margin = 20
item_width = panel.size[0] - 2 * margin - 20  # item width (pixels)
# ---------------------------------
# Place items top to bottom; add top margin so first row is not clipped.
top_margin = margin + slot_h
items = []
for i, label in enumerate(["Option A", "Option B", "Option C"]):
    item = ListBoxItem2D(
        list_box=None,
        size=(item_width, slot_h),
        text_color=(0.2, 0.2, 0.2),
        selected_color=(0.9, 0.6, 0.6),
        unselected_color=(0.6, 0.6, 0.6),
        background_opacity=1.0,
    )
    item.element = label
    panel.add_element(item, (margin, top_margin + i * slot_h))
    items.append(item)

scene.add(panel)
# Select Option A after panel is in scene so selected state is visible.
items[0].select()

if __name__ == "__main__":
    show_manager = ShowManager(
        scene=scene,
        size=(800, 600),
        title="FURY ListBoxItem2D (v2) Example",
    )
    show_manager.start()
