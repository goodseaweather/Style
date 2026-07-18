from pathlib import Path
from typing import Dict, List, Optional

from PIL import Image, ImageOps

from models import ClothingItem
from settings import CATEGORY_DIRS


class ImageLoader:
    def __init__(self, wardrobe_folder: Optional[Path]):
        self.wardrobe_folder = Path(wardrobe_folder or ".")
        self.inventory: Dict[str, List[ClothingItem]] = {category: [] for category in CATEGORY_DIRS}

    def load(self) -> Dict[str, List[ClothingItem]]:
        for category_name, folder_name in CATEGORY_DIRS.items():
            folder = self.wardrobe_folder / folder_name
            if not folder.exists():
                continue
            for path in sorted(folder.rglob("*.png")):
                try:
                    image = Image.open(path)
                    image = ImageOps.exif_transpose(image).convert("RGBA")
                    item = ClothingItem(category=category_name, path=path, name=path.stem, image=image)
                    self.inventory[category_name].append(item)
                except Exception:
                    continue
        return self.inventory
