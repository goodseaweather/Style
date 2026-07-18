import random
from typing import Dict, List, Optional, Set, Tuple

from models import ClothingItem, Outfit
from settings import BOTTOM_CATEGORIES, DRESS_CATEGORIES, TOP_LIKE_CATEGORIES


class OutfitRules:
    def __init__(self, inventory: Dict[str, List[ClothingItem]]):
        self.inventory = inventory
        self.random = random.Random()

    def generate_unique_outfits(self, count: int, used_signatures: Optional[Set[str]] = None) -> List[Outfit]:
        if used_signatures is None:
            used_signatures = set()
        generated: List[Outfit] = []
        while len(generated) < count:
            outfit = self._build_outfit()
            if not outfit:
                break
            if outfit.signature in used_signatures:
                continue
            used_signatures.add(outfit.signature)
            generated.append(outfit)
        return generated

    def _build_outfit(self) -> Optional[Outfit]:
        outfit = Outfit()
        dress_item = self._pick_random(DRESS_CATEGORIES)
        top_item = None
        bottom_item = None

        if dress_item:
            outfit.add_item(dress_item)
        else:
            top_item = self._pick_random(TOP_LIKE_CATEGORIES)
            if top_item:
                outfit.add_item(top_item)
            bottom_item = self._pick_random(BOTTOM_CATEGORIES)
            if bottom_item:
                outfit.add_item(bottom_item)

        if not dress_item and top_item and self.random.random() < 0.35:
            blazer_item = self._pick_random(("Blazers",))
            if blazer_item:
                outfit.add_item(blazer_item)

        if self.random.random() < 0.3:
            coat_item = self._pick_random(("Coats",))
            if coat_item:
                if dress_item or (top_item and bottom_item):
                    outfit.add_item(coat_item)
                elif top_item or bottom_item:
                    outfit.add_item(coat_item)

        if self.random.random() < 0.7:
            shoe_item = self._pick_random(("Shoes",))
            if shoe_item:
                outfit.add_item(shoe_item)

        if self.random.random() < 0.5:
            bag_item = self._pick_random(("Bags",))
            if bag_item:
                outfit.add_item(bag_item)

        if self.random.random() < 0.6:
            accessory_item = self._pick_random(("Accessories",))
            if accessory_item:
                outfit.add_item(accessory_item)

        if not outfit.items:
            return None

        outfit.signature = "|".join(f"{item.category}:{item.name}" for item in outfit.items)
        return outfit

    def _pick_random(self, categories: Tuple[str, ...]) -> Optional[ClothingItem]:
        for category in categories:
            items = self.inventory.get(category, [])
            if items:
                return self.random.choice(items)
        return None
