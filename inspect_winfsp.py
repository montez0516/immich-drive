import inspect
from winfspy import BaseFileSystemOperations

methods = [
    "__init__",
    "ll_open",
    "ll_create",
    "ll_cleanup",
    "ll_close",
    "ll_get_file_info"
]

for method in methods:
    print(f"\n{'=' * 50}")
    print(method)
    print('=' * 50)

    print(inspect.getsource(
        getattr(BaseFileSystemOperations, method)
    ))