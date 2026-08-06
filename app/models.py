from dataclasses import dataclass, field
from typing import List


@dataclass
class Plant:
    family: str
    genus: str
    species: str
    common_name: str
    description: str
    photo_filenames: List[str] = field(default_factory=list)
    anomalous: bool = False
    edible: bool = False
    ornamental: bool = False
    seen: bool = False
    note: str = ""

    @property
    def id(self) -> str:
        return f"{self.genus}_{self.species}".lower()

    @property
    def scientific_name(self) -> str:
        return f"{self.genus} {self.species}"

    @property
    def sort_key(self):
        return (self.family.lower(), self.genus.lower(), self.species.lower())
