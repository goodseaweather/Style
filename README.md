# Outfit Presentation Generator

A complete Python 3.12 desktop application for professional personal stylists to generate fashion moodboard presentations from transparent PNG wardrobe images.

## Features

- Modern Canva-like CustomTkinter desktop UI
- Wardrobe folder scanning for clothing categories
- Automatic outfit generation with fashion rules
- Multiple templates such as Luxury, Classic, Catalog, and Grid
- PowerPoint, PNG, and PDF export
- Modular architecture for future expansion

## Project Structure

- main.py
- ui.py
- generator.py
- layout_engine.py
- ppt_export.py
- image_loader.py
- rules.py
- templates.py
- settings.py
- models.py
- utils.py

## Installation

On Windows:

1. Install Python 3.12.
2. Open a terminal in the project folder.
3. Run:

   pip install -r requirements.txt

4. Launch the app:

   python main.py

## Notes

- Place your wardrobe images in a folder with the expected subfolders:
  - Tops
  - Blouses
  - Shirts
  - Sweaters
  - Blazers
  - Coats
  - Dresses
  - Skirts
  - Pants
  - Jeans
  - Shorts
  - Leggings
  - Tights
  - Shoes
  - Bags
  - Accessories

- Every folder should contain transparent PNG files.
