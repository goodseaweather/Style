from pathlib import Path
from typing import List, Optional, Set, Tuple

from PIL import Image, ImageOps

from image_loader import ImageLoader
from layout_engine import LayoutEngine
from models import ClothingItem, GenerationSettings, Outfit, Template
from ppt_export import PowerPointExporter
from rules import OutfitRules
from templates import TemplateManager
from utils import ensure_directory, sanitize_name


class PresentationGenerator:
    def __init__(self, settings: GenerationSettings):
        self.settings = settings
        self.loader = ImageLoader(settings.wardrobe_folder)
        self.inventory = self.loader.load()
        self.template_manager = TemplateManager()
        self.template = self.template_manager.get_template(settings.template_name)
        self.rules = OutfitRules(self.inventory)

    def generate(self) -> Tuple[List[Image.Image], List[Path]]:
        if self.settings.uploaded_images:
            outfits = self._build_outfits_from_uploads(self.settings.uploaded_images)
        else:
            outfits = self.rules.generate_unique_outfits(self.settings.outfit_count)
        pages = []
        exported_files = []

        layout_engine = LayoutEngine(self.template, self.settings.presentation_size)
        for page_index in range(0, len(outfits), self.settings.outfits_per_page):
            batch = outfits[page_index : page_index + self.settings.outfits_per_page]
            page_image = layout_engine.render_outfit_page(batch)
            pages.append(page_image)

        if "PowerPoint" in self.settings.output_formats:
            exporter = PowerPointExporter(self.settings.output_folder)
            ppt_path = exporter.export(pages, sanitize_name(self.settings.template_name))
            exported_files.append(ppt_path)

        if "PNG" in self.settings.output_formats:
            output_dir = ensure_directory(self.settings.output_folder / "png")
            for index, page in enumerate(pages, start=1):
                path = output_dir / f"page_{index:03d}.png"
                page.save(path)
                exported_files.append(path)

        if "PDF" in self.settings.output_formats:
            output_dir = ensure_directory(self.settings.output_folder / "pdf")
            for index, page in enumerate(pages, start=1):
                try:
                    from reportlab.lib.pagesizes import letter
                    from reportlab.pdfgen import canvas
                except Exception:
                    continue
                path = output_dir / f"page_{index:03d}.pdf"
                c = canvas.Canvas(str(path), pagesize=letter)
                c.drawInlineImage(str(page), 0, 0, width=letter[0], height=letter[1])
                c.save()
                exported_files.append(path)

        return pages, exported_files

    def _build_outfits_from_uploads(self, image_paths: Tuple[Path, ...]) -> List[Outfit]:
        outfits: List[Outfit] = []
        for path in image_paths:
            try:
                image = Image.open(path)
                image = ImageOps.exif_transpose(image).convert("RGBA")
            except Exception:
                continue
            item = ClothingItem(category="Uploaded", path=path, name=path.stem, image=image)
            outfit = Outfit(items=[item], signature=path.stem)
            outfits.append(outfit)
        return outfits
