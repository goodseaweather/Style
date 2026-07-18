import tkinter as tk
from pathlib import Path
from tkinter import filedialog, messagebox
from typing import List, Tuple

import customtkinter as ctk

from generator import PresentationGenerator
from models import GenerationSettings, Template
from templates import TemplateManager
from settings import APP_NAME, DEFAULT_OUTPUT_FOLDER, PRESENTATION_SIZES


class OutfitGeneratorApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")
        self.title(APP_NAME)
        self.geometry("1080x760")
        self.minsize(960, 720)

        self.template_manager = TemplateManager()
        self.selected_folder = None
        self.uploaded_images = []
        self.output_folder = DEFAULT_OUTPUT_FOLDER

        self._build_ui()

    def _build_ui(self):
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(0, weight=1)

        main = ctk.CTkFrame(self)
        main.grid(row=0, column=0, sticky="nsew", padx=20, pady=20)
        main.grid_columnconfigure(1, weight=1)

        title = ctk.CTkLabel(main, text=APP_NAME, font=ctk.CTkFont(size=24, weight="bold"))
        title.grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 16))

        left = ctk.CTkFrame(main, corner_radius=16)
        left.grid(row=1, column=0, sticky="nsw", padx=(0, 16), pady=(0, 0))
        left.grid_columnconfigure(0, weight=1)

        right = ctk.CTkFrame(main, corner_radius=16)
        right.grid(row=1, column=1, sticky="nsew")
        right.grid_columnconfigure(0, weight=1)
        right.grid_rowconfigure(0, weight=1)

        self._build_left_panel(left)
        self._build_right_panel(right)

    def _build_left_panel(self, parent):
        ctk.CTkLabel(parent, text="Source", font=ctk.CTkFont(size=16, weight="bold")).grid(row=0, column=0, sticky="w", padx=16, pady=(16, 6))
        self.folder_var = tk.StringVar(value="Select wardrobe folder (optional)")
        ctk.CTkButton(parent, text="Choose Folder", command=self.choose_folder).grid(row=1, column=0, sticky="ew", padx=16, pady=(0, 10))
        ctk.CTkLabel(parent, textvariable=self.folder_var, wraplength=220, justify="left", text_color="gray").grid(row=2, column=0, sticky="w", padx=16, pady=(0, 10))

        self.upload_var = tk.StringVar(value="No images selected")
        ctk.CTkButton(parent, text="Upload Images", command=self.upload_images).grid(row=3, column=0, sticky="ew", padx=16, pady=(0, 10))
        ctk.CTkLabel(parent, textvariable=self.upload_var, wraplength=220, justify="left", text_color="gray").grid(row=4, column=0, sticky="w", padx=16, pady=(0, 10))

        ctk.CTkLabel(parent, text="Template", font=ctk.CTkFont(size=16, weight="bold")).grid(row=5, column=0, sticky="w", padx=16, pady=(10, 6))
        self.template_var = tk.StringVar(value="Luxury")
        self.template_menu = ctk.CTkOptionMenu(parent, values=self.template_manager.list_names(), variable=self.template_var)
        self.template_menu.grid(row=6, column=0, sticky="ew", padx=16, pady=(0, 10))

        ctk.CTkLabel(parent, text="Outfit Count", font=ctk.CTkFont(size=16, weight="bold")).grid(row=7, column=0, sticky="w", padx=16, pady=(10, 6))
        self.count_var = tk.IntVar(value=8)
        ctk.CTkEntry(parent, textvariable=self.count_var).grid(row=8, column=0, sticky="ew", padx=16, pady=(0, 10))

        ctk.CTkLabel(parent, text="Outfits per Page", font=ctk.CTkFont(size=16, weight="bold")).grid(row=9, column=0, sticky="w", padx=16, pady=(10, 6))
        self.per_page_var = tk.StringVar(value="4")
        ctk.CTkOptionMenu(parent, values=["1", "2", "3", "4", "5", "6"], variable=self.per_page_var).grid(row=10, column=0, sticky="ew", padx=16, pady=(0, 10))

        ctk.CTkLabel(parent, text="Presentation Size", font=ctk.CTkFont(size=16, weight="bold")).grid(row=11, column=0, sticky="w", padx=16, pady=(10, 6))
        self.size_var = tk.StringVar(value="A4 Landscape")
        ctk.CTkOptionMenu(parent, values=list(PRESENTATION_SIZES.keys()), variable=self.size_var).grid(row=12, column=0, sticky="ew", padx=16, pady=(0, 10))

        ctk.CTkLabel(parent, text="Export", font=ctk.CTkFont(size=16, weight="bold")).grid(row=13, column=0, sticky="w", padx=16, pady=(10, 6))
        self.export_var = tk.StringVar(value="PowerPoint")
        self.export_menu = ctk.CTkOptionMenu(parent, values=["PowerPoint", "PNG", "PDF"], variable=self.export_var, command=self.on_export_change)
        self.export_menu.grid(row=14, column=0, sticky="ew", padx=16, pady=(0, 10))

        ctk.CTkButton(parent, text="Generate Moodboard", command=self.generate_presentations, fg_color="#4F46E5", hover_color="#4338CA").grid(row=15, column=0, sticky="ew", padx=16, pady=(16, 16))

    def _build_right_panel(self, parent):
        self.info_text = ctk.CTkTextbox(parent, height=20, wrap="word")
        self.info_text.grid(row=0, column=0, sticky="nsew", padx=16, pady=16)
        self.info_text.insert("0.0", "Welcome to Outfit Presentation Generator.\n\nYou can now upload your own images directly and generate moodboards from them.")
        self.info_text.configure(state="disabled")

    def choose_folder(self):
        folder = filedialog.askdirectory(title="Select wardrobe folder")
        if folder:
            self.selected_folder = Path(folder)
            self.folder_var.set(str(self.selected_folder))
            self.log(f"Loaded wardrobe folder: {self.selected_folder}")

    def upload_images(self):
        files = filedialog.askopenfilenames(title="Select image files", filetypes=[("Image files", "*.png *.jpg *.jpeg *.webp *.bmp")])
        if files:
            self.uploaded_images = [Path(file) for file in files]
            self.upload_var.set(f"{len(self.uploaded_images)} image(s) selected")
            self.log(f"Loaded {len(self.uploaded_images)} uploaded image(s).")

    def on_export_change(self, _):
        self.log(f"Export format set to {self.export_var.get()}")

    def log(self, message: str):
        self.info_text.configure(state="normal")
        self.info_text.insert("end", f"\n{message}")
        self.info_text.see("end")
        self.info_text.configure(state="disabled")

    def generate_presentations(self):
        if not self.selected_folder and not self.uploaded_images:
            messagebox.showerror("Missing source", "Please choose a wardrobe folder or upload images first.")
            return

        try:
            count = int(self.count_var.get())
            per_page = int(self.per_page_var.get()) if self.per_page_var.get().isdigit() else 4
            settings = GenerationSettings(
                wardrobe_folder=self.selected_folder,
                uploaded_images=tuple(self.uploaded_images),
                outfit_count=max(1, min(count, 5000)),
                outfits_per_page=max(1, min(per_page, 6)),
                presentation_size=self.size_var.get(),
                output_formats=(self.export_var.get(),),
                template_name=self.template_var.get(),
                output_folder=DEFAULT_OUTPUT_FOLDER,
            )
            generator = PresentationGenerator(settings)
            pages, exported = generator.generate()
            self.log(f"Generated {len(pages)} page(s) and exported {len(exported)} file(s).")
            messagebox.showinfo("Success", f"Generation complete. Files saved to {DEFAULT_OUTPUT_FOLDER}")
        except Exception as exc:
            messagebox.showerror("Generation failed", str(exc))


def run():
    app = OutfitGeneratorApp()
    app.mainloop()
