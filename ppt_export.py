from pathlib import Path
from typing import List

from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt

from models import Outfit
from settings import PRESENTATION_SIZES
from utils import ensure_directory, sanitize_name


class PowerPointExporter:
    def __init__(self, output_folder: Path):
        self.output_folder = ensure_directory(output_folder)

    def export(self, slides: List[Image.Image], base_name: str) -> Path:
        prs = Presentation()
        prs.slide_width = Inches(13.333)
        prs.slide_height = Inches(7.5)

        for index, img in enumerate(slides):
            slide = prs.slides.add_slide(prs.slide_layouts[6])
            slide.background.fill.solid()
            slide.background.fill.fore_color.rgb = (0xFF, 0xFF, 0xFF)

            image_path = self.output_folder / f"{sanitize_name(base_name)}_{index + 1}.png"
            img.save(image_path)
            slide.shapes.add_picture(str(image_path), 0, 0, prs.slide_width, prs.slide_height)

        path = self.output_folder / f"{sanitize_name(base_name)}.pptx"
        prs.save(path)
        return path
