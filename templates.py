from typing import List, Tuple

from models import Template
from settings import DEFAULT_SLOT_COORDINATES, DEFAULT_TEMPLATE_DEFINITIONS


class TemplateManager:
    def __init__(self) -> None:
        self.templates: List[Template] = []
        self._load_defaults()

    def _load_defaults(self) -> None:
        for name, definition in DEFAULT_TEMPLATE_DEFINITIONS.items():
            slots = definition["slots"]
            self.templates.append(
                Template(
                    name=name,
                    slots=slots,
                    coordinates=DEFAULT_SLOT_COORDINATES[slots],
                    mode=definition["mode"],
                )
            )

    def get_template(self, name: str) -> Template:
        for template in self.templates:
            if template.name == name:
                return template
        return self.templates[0]

    def add_template(self, template: Template) -> None:
        self.templates.append(template)

    def update_template(self, name: str, coordinates: List[Tuple[float, float, float, float]]) -> None:
        for template in self.templates:
            if template.name == name:
                template.coordinates = coordinates
                return

    def list_names(self) -> List[str]:
        return [template.name for template in self.templates]
