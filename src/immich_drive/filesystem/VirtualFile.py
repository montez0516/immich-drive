from .VirtualEntry import VirtualEntry
from .EntryMetadata import EntryMetadata
from .EntryAttributes import EntryAttributes

class VirtualFile(VirtualEntry):
    def __init__(self, name : str, data : bytes):
        self._data = data

        super().__init__(name, EntryMetadata(len(self._data), EntryAttributes.READONLY))

    def get_size(self) -> int:
        return self._metadata.size

    def read(self, offset : int, length : int) -> bytes:
        content = self._data[offset: offset + length]

        self.metadata.update_timestamps("access_time")

        return content
    def is_directory(self):
        return False
