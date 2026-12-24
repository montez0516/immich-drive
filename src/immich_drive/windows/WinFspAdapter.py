from winfspy import BaseFileSystemOperations
from winfspy.plumbing.exceptions import NTStatusObjectNameNotFound, NTStatusEndOfFile, NTStatusError, NTStatusMediaWriteProtected
from winfspy.plumbing.status import NTSTATUS
from immich_drive.filesystem.VirtualFileSystem import VirtualFileSystem
from immich_drive.filesystem.EntryHandle import EntryHandle
from immich_drive.filesystem.EntryMetadata import EntryMetadata
from .WindowsUtils import unix_to_filetime, calculate_allocation_size
from .WindowsSecurityUtils import create_security_descriptor

class WinFspAdapter(BaseFileSystemOperations):
    def __init__(self, virtual_filesystem : VirtualFileSystem):
        super().__init__()
        self._virtual_filesystem = virtual_filesystem
        self._security_descriptor = create_security_descriptor() 
    def get_volume_info(self) -> dict:
        volume_info = self._virtual_filesystem.get_volume_info()

        return {"volume_label":volume_info.label, "total_size": volume_info.total_size, "free_size":volume_info.free_size}

    def open(self, file_name, create_options, granted_access) -> EntryHandle:
        try:
            return  self._virtual_filesystem.open(file_name)
        except FileNotFoundError as exc:
            raise NTStatusObjectNameNotFound() from exc

    def close(self, file_context : EntryHandle) -> None:
        self._virtual_filesystem.close(file_context)

    def read(self, file_context : EntryHandle, offset : int, length : int) -> bytes:
        try:
            content = self._virtual_filesystem.read(file_context, offset, length)
            if length > 0 and len(content) == 0:
                raise NTStatusEndOfFile()
            return content
        except ValueError as exc:
            raise NTStatusError(NTSTATUS.STATUS_INVALID_HANDLE) from exc
        except IsADirectoryError as exc:
            raise NTStatusError(NTSTATUS.STATUS_FILE_IS_A_DIRECTORY) from exc

    def _convert_metadata(self, metadata : EntryMetadata) -> dict:
        return {
                    "file_attributes":metadata.attributes,
                    "file_size":metadata.size,
                    "creation_time":unix_to_filetime(metadata.creation_time),
                    "last_access_time":unix_to_filetime(metadata.access_time),
                    "last_write_time":unix_to_filetime(metadata.modification_time),
                    "change_time":unix_to_filetime(metadata.change_time),
                    "allocation_size":calculate_allocation_size(metadata.size)
                }


    def get_file_info(self, file_context):
        try:
            file_info = self._virtual_filesystem.get_file_info(file_context)
        except ValueError as exc:
            raise NTStatusError(NTSTATUS.STATUS_INVALID_HANDLE) from exc

        return self._convert_metadata(file_info)

    def read_directory(self, file_context : EntryHandle, marker: str | None) -> list[dict]:
        try:
            children = self._virtual_filesystem.read_directory(file_context)
        except ValueError as exc:
            raise NTStatusError(NTSTATUS.STATUS_INVALID_HANDLE) from exc
        except NotADirectoryError as exc:
            raise NTStatusError(NTSTATUS.STATUS_NOT_A_DIRECTORY) from exc
        
        converted_entries = []
        if file_context.entry is not self._virtual_filesystem.root:
            current_dir = {
                "file_name":".",
                **self._convert_metadata(file_context.entry.metadata)
            }
            parent_dir = {
                "file_name":"..",
                **self._convert_metadata(file_context.entry.parent.metadata)
            }
            converted_entries.append(current_dir)
            converted_entries.append(parent_dir)

        for child in children:
            converted_child = {
                "file_name":child.name,
                **self._convert_metadata(child.metadata)
            }
            converted_entries.append(converted_child)
        
        converted_entries.sort(key=lambda e: e["file_name"].casefold())


        if marker is not None:
            casefold_marker = marker.casefold()
            converted_entries = [entry for entry in converted_entries if entry["file_name"].casefold() > casefold_marker]
        
        return converted_entries

    def get_security_by_name(self, file_name : str):

        entry = self._virtual_filesystem.resolve_path(file_name)

        if entry is None:
            raise NTStatusObjectNameNotFound()

        return (entry.metadata.attributes, self._security_descriptor.handle, self._security_descriptor.size)

    def get_security(self, file_context : EntryHandle):
        try:
            self._virtual_filesystem.get_file_info(file_context)
        except ValueError as exc:
            raise NTStatusError(NTSTATUS.STATUS_INVALID_HANDLE) from exc

        return (self._security_descriptor.handle, self._security_descriptor.size)
    def cleanup(self, file_context, file_name, flags):
        pass

    def write(self, file_context, buffer, offset, write_to_end_of_file, constrained_io):
        raise NTStatusMediaWriteProtected()

    def create(self, file_name, create_options, granted_access, file_attributes, security_descriptor, allocation_size):
        raise NTStatusMediaWriteProtected()

    def overwrite(self, file_context, file_attributes, replace_file_attributes, allocation_size):
        raise NTStatusMediaWriteProtected()

    def rename(self, file_context, file_name, new_file_name, replace_if_exists):
        raise NTStatusMediaWriteProtected()

    def set_delete(self, file_context, file_name, delete_file):
        if delete_file:
            raise NTStatusMediaWriteProtected()

    def can_delete(self, file_context, file_name):
        raise NTStatusMediaWriteProtected()

    def set_basic_info(self, file_context, file_attributes, creation_time, last_access_time, last_write_time, change_time, file_info):
        raise NTStatusMediaWriteProtected()

    def set_file_size(self, file_context, new_size, set_allocation_size):
        raise NTStatusMediaWriteProtected()

    def set_security(self, file_context, security_information, modification_descriptor):
        raise NTStatusMediaWriteProtected()

    def set_volume_label(self, volume_label):
        raise NTStatusMediaWriteProtected()

    def set_reparse_point(self, file_context, file_name, buffer, size):
        raise NTStatusMediaWriteProtected()

    def delete_reparse_point(self, file_context, file_name, buffer, size):
        raise NTStatusMediaWriteProtected()

    def flush(self, file_context):
        pass