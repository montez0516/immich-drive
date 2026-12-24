from src.filesystem.VirtualFileSystem import VirtualFileSystem
from src.filesystem.VirtualDirectory import VirtualDirectory
from src.filesystem.VirtualFile import VirtualFile
from src.windows.WinFspAdapter import WinFspAdapter
from winfspy import FileSystem


def create_test_filesystem() -> VirtualFileSystem:
    fs = VirtualFileSystem()
    photos = VirtualDirectory("photos")

    fs.root.add_child(photos)
    
    sample = VirtualFile("sample.txt", b"This is a sample photo placeholder.")
    photos.add_child(sample)

    documents = VirtualDirectory("documents")

    fs.root.add_child(documents)

    example = VirtualFile("example.txt", b"This is an example document.")
    documents.add_child(example)

    hello = VirtualFile("hello.txt", b"Hello from my virtual filesystem!")

    fs.root.add_child(hello)

    return fs


virtual_filesystem = create_test_filesystem()
adapter = WinFspAdapter(virtual_filesystem)

filesystem = FileSystem(
    mountpoint="I:",
    operations=adapter,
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

try:
    filesystem.start()

    print("Immich Drive mounted at I:")
    input("Press Enter to unmount the drive...")
except KeyboardInterrupt:
    pass
finally:
    if filesystem.started:
        filesystem.stop()