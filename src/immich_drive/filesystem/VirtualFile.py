from .VirtualEntry import VirtualEntry
from .EntryMetadata import EntryMetadata
from .EntryAttributes import EntryAttributes
from collections.abc import Callable

class VirtualFile(VirtualEntry):
    def __init__(self, name : str, data : bytes):
        self._data = data
        self._callback : Callable[[int, int], bytes] | None = None
        super().__init__(name, EntryMetadata(len(self._data), EntryAttributes.READONLY))

    def get_size(self) -> int:
        return self._metadata.size

    def set_read_callback(self, callback : Callable[[int, int], bytes]):
        self._callback = callback

    def read(self, offset : int, length : int) -> bytes:
        print(self.name, offset, length, self.metadata.size)
        content = b''
        if self._callback is not None:
            content = self._callback(offset, length)
        else:
            content = self._data[offset: offset + length]

        self.metadata.update_timestamps("access_time")

        return content
    def is_directory(self):
        return False
