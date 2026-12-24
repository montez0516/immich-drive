from .VirtualEntry import VirtualEntry

class EntryHandle:
    def __init__(self, entry : VirtualEntry):
        self._entry : VirtualEntry = entry
        self._closed = False

    @property
    def entry(self) -> VirtualEntry:
        return self._entry

    @property
    def closed(self) -> bool:
        return self._closed

    def close(self):
        self._closed = True
    