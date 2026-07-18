from pathlib import Path
from typing import List, Tuple

from PIL import Image, ImageDraw, ImageOps

from models import ClothingItem, Outfit, Template
from settings import CATEGORY_LAYOUT_COORDINATES, PRESENTATION_SIZES
from utils import normalize_coordinates


class LayoutEngine:
    def __init__(self, template: Template, presentation_size: str):
        self.template = template
        self.width, self.height = PRESENTATION_SIZES[presentation_size]
        self.coordinates = normalize_coordinates(self.width, self.height, template.coordinates)

    def render_outfit_page(self, outfits: List[Outfit]) -> Image.Image:
        canvas = Image.new("RGBA", (self.width, self.height), (255, 255, 255, 255))
        draw = ImageDraw.Draw(canvas)
        draw.rectangle((0, 0, self.width - 1, self.height - 1), outline=(230, 230, 230, 255), width=2)

        for index, outfit in enumerate(outfits[: self.template.slots]):
            if index >= len(self.coordinates):
                break
            self._place_outfit(canvas, outfit, self.coordinates[index])
        return canvas

    def _place_outfit(self, canvas: Image.Image, outfit: Outfit, box: Tuple[int, int, int, int]) -> None:
        x, y, w, h = box
        if not outfit.items:
            return

        for item in outfit.items:
            if item.image is None:
                continue
            relative_box = CATEGORY_LAYOUT_COORDINATES.get(item.category, (0.12, 0.18, 0.36, 0.42))
            slot_x, slot_y, slot_w, slot_h = relative_box
            item_x = int(x + slot_x * w)
            item_y = int(y + slot_y * h)
            item_w = int(slot_w * w)
            item_h = int(slot_h * h)
            resized = self._resize_to_fit(item.image, item_w, item_h)
            paste_x = item_x + max(0, (item_w - resized.width) // 2)
            paste_y = item_y + max(0, (item_h - resized.height) // 2)
            canvas.alpha_composite(resized, (paste_x, paste_y))

    def _resize_to_fit(self, image: Image.Image, max_width: int, max_height: int) -> Image.Image:
        width, height = image.size
        scale = min(max_width / width, max_height / height, 1.0)
        new_size = (max(int(width * scale), 1), max(int(height * scale), 1))
        return image.resize(new_size, Image.Resampling.LANCZOS)
