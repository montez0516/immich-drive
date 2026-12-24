from pathlib import PureWindowsPath
from .VirtualEntry import VirtualEntry
from .VirtualDirectory import VirtualDirectory
from .VirtualFile import VirtualFile
from .EntryHandle import EntryHandle
from .EntryMetadata import EntryMetadata
from .VolumeInfo import VolumeInfo


class VirtualFileSystem:
    def __init__(self, label: str = "Immich Drive", total_size : int = 1024 ** 4):
        self._root = VirtualDirectory("\\")
        self._label = label
        self._total_size = total_size
    @property
    def root(self) -> VirtualDirectory:
        return self._root

    def resolve_path(self, path : str) -> VirtualEntry | None:
        windows_path = PureWindowsPath(path)
        if not path or not windows_path.root or windows_path.drive or ".." in windows_path.parts:
            return None

        current_entry = self._root

        parts = windows_path.parts[1:]

        for part in parts:
            if current_entry is None or not current_entry.is_directory():
                return None
            current_entry = current_entry.get_child(part)
        return current_entry

    def open(self, path : str) -> EntryHandle:
        entry = self.resolve_path(path)

        if entry is None:
            raise FileNotFoundError(f"File {path} does not exist")
        
        handle = EntryHandle(entry)

        return handle
    def close(self, handle : EntryHandle):
        handle.close()

    def _validate_handle(self, handle : EntryHandle):
        if handle.closed:
            raise ValueError("Cannot access closed EntryHandle")

    def read(self, handle : EntryHandle, offset : int, length : int) -> bytes:
        self._validate_handle(handle)

        if handle.entry.is_directory():
            raise IsADirectoryError("Cannot read from a directory EntryHandle")

        if isinstance(handle.entry, VirtualFile):
            return handle.entry.read(offset, length)

        raise TypeError("Unsupported entry type")

    def read_directory(self, handle : EntryHandle) -> list[VirtualEntry]:
        self._validate_handle(handle)
        
        if not handle.entry.is_directory():
            raise NotADirectoryError("Cannot read children from a file EntryHandle")
        
        if isinstance(handle.entry, VirtualDirectory):
            return handle.entry.list_children()
        
        raise TypeError("Unsupported entry type")

    def get_file_info(self, handle : EntryHandle) -> EntryMetadata:
        self._validate_handle(handle)

        return handle.entry.metadata

    def _calculate_used_size(self, entry: VirtualEntry) -> int:
        if not entry.is_directory():
            return entry.metadata.size

        total = 0

        if isinstance(entry, VirtualDirectory):
            for child in entry.list_children():
                total += self._calculate_used_size(child)

        return total

    def get_volume_info(self) -> VolumeInfo:
        used_size = self._calculate_used_size(self._root)
        volume_info = VolumeInfo(self._label, self._total_size, self._total_size - used_size)

        return volume_info
