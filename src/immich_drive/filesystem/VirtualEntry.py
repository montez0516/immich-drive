from __future__ import annotations
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .VirtualDirectory import VirtualDirectory
from .EntryMetadata import EntryMetadata

class VirtualEntry:
    def __init__(self, name : str, metadata : EntryMetadata):
        self._name = name
        self._metadata = metadata
        self._parent : VirtualDirectory | None = None
    @property
    def name(self) -> str:
        return self._name

    @property
    def metadata(self) -> EntryMetadata:
        return self._metadata

    def is_directory(self) -> bool:
        raise NotImplementedError

    @property
    def parent(self) -> VirtualDirectory | None:
        return self._parent

    def set_parent(self, new_parent : VirtualDirectory):
        if self._parent is not None:
            raise ValueError("VirtualEntry already has parent")

        current_parent = new_parent
        while current_parent is not None:
            if current_parent is self:
                raise ValueError("Setting VirtualEntry parent would cause a cycle")
            current_parent = current_parent.parent

        self._parent = new_parent
    
    def clear_parent(self):
        self._parent = None