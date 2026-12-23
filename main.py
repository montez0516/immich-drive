from VirtualFileSystem import VirtualFileSystem
from VirtualFile import VirtualFile
from WinFspAdapter import WinFspAdapter
from winfspy.plumbing.exceptions import (
    NTStatusObjectNameNotFound,
    NTStatusError
)
from winfspy.plumbing.status import NTSTATUS

def assert_write_protected(operation, *args, **kwargs):
    try:
        operation(*args, **kwargs)
    except NTStatusError as exc:
        assert exc.value == NTSTATUS.STATUS_MEDIA_WRITE_PROTECTED
    else:
        raise AssertionError(
            f"{operation.__name__} did not reject mutation"
        )

fs = VirtualFileSystem()


fs = VirtualFileSystem()
fs.root.add_child(VirtualFile("test.txt", b"Hello World"))

adapter = WinFspAdapter(fs)
handle = adapter.open(r"\test.txt", 0, 0)

assert_write_protected(
    adapter.write, handle, b"Modified", 0, False, False
)

assert_write_protected(
    adapter.set_file_size, handle, 100, False
)

assert_write_protected(
    adapter.can_delete, handle, r"\test.txt"
)

assert_write_protected(
    adapter.set_delete, handle, r"\test.txt", True
)

assert_write_protected(
    adapter.rename,
    handle,
    r"\test.txt",
    r"\renamed.txt",
    False
)

# Non-mutating operations should succeed
adapter.set_delete(handle, r"\test.txt", False)
adapter.flush(handle)
adapter.cleanup(handle, r"\test.txt", 0)

# Verify that the file remains unchanged
assert adapter.read(handle, 0, 11) == b"Hello World"
assert fs.resolve_path(r"\renamed.txt") is None

adapter.close(handle)

print("Read-only enforcement tests passed!")