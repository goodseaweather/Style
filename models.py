from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Tuple


@dataclass
class ClothingItem:
    category: str
    path: Path
    name: str
    image: object = None


@dataclass
class Outfit:
    items: List[ClothingItem] = field(default_factory=list)
    signature: str = ""

    def add_item(self, item: ClothingItem) -> None:
        self.items.append(item)

    def categories(self) -> List[str]:
        return [item.category for item in self.items]


@dataclass
class Template:
    name: str
    slots: int
    coordinates: List[Tuple[float, float, float, float]]
    mode: str = "grid"


@dataclass
class GenerationSettings:
    wardrobe_folder: Optional[Path] = None
    uploaded_images: Tuple[Path, ...] = ()
    outfit_count: int = 8
    outfits_per_page: int = 4
    presentation_size: str = "A4 Landscape"
    output_formats: Tuple[str, ...] = ("PowerPoint",)
    template_name: str = "Luxury"
    output_folder: Path = Path("generated_outputs")
