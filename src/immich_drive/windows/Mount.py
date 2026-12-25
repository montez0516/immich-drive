from immich_drive.filesystem import VirtualFileSystem
from .WinFspAdapter import WinFspAdapter
from winfspy import FileSystem
from immich_drive.filesystem import VirtualDirectory

class Mount():
    def __init__(self, volume_label : str = "Immich Drive", total_size : int = 1024 ** 4):
        self._vfs = VirtualFileSystem(volume_label, total_size)
        self._adapter = WinFspAdapter(self._vfs)
        self._fs = FileSystem(
            mountpoint="I:",
            operations=self._adapter,
            debug=True,
            sector_size=512,
            sectors_per_allocation_unit=8,
            max_component_length=255,
            case_sensitive_search=False,
            case_preserved_names=True,
            unicode_on_disk=True,
            persistent_acls=True,
            read_only_volume=True,
            reparse_points=False,
            named_streams=False,
            hard_links=False,
            extended_attributes=False,
            file_info_timeout=1000,
            file_system_name="ImmichFS",
            um_file_context_is_user_context2=True
        )

    def start(self):
        try:
            self._fs.start()

            print("Immich Drive mounted at I:")
            input("Press Enter to unmount the drive...")
        except KeyboardInterrupt:
            pass
        finally:
            if self._fs.started:
                self.stop()
    def stop(self):
        self._fs.stop()

    @property
    def root(self) -> VirtualDirectory:
        return self._vfs.root

    
    