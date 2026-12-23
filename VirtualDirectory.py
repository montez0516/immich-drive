from VirtualEntry import VirtualEntry
from EntryMetadata import EntryMetadata
from EntryAttributes import EntryAttributes
from WindowsPathUtils import validate_filename

class VirtualDirectory(VirtualEntry):
    def __init__(self, name : str):
        super().__init__(name, EntryMetadata(attributes=EntryAttributes.DIRECTORY))
        self._children : dict[str, VirtualEntry] = {}

    def add_child(self, child : VirtualEntry):
        if self.get_child(child.name) is not None:
            raise FileExistsError

        validate_filename(child.name)
        child.set_parent(self)
        
        self._children[child.name.casefold()] = child

        self.metadata.update_timestamps("modification_time", "change_time")
        
    def get_child(self, name : str) -> VirtualEntry | None:
        return self._children.get(name.casefold())

    def remove_child(self, name : str):
        if self.get_child(name) is None:
            return False
        
        child = self._children.pop(name.casefold())
        child.clear_parent()
        
        self.metadata.update_timestamps("modification_time", "change_time")

        return True

    def list_children(self) -> list[VirtualEntry]:
        return list(self._children.values())

    def is_directory(self):
        return True