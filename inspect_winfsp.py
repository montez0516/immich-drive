import inspect
from winfspy import BaseFileSystemOperations

for name, method in inspect.getmembers(
    BaseFileSystemOperations,
    predicate=inspect.isfunction
):
    if not name.startswith("_"):
        print(f"{name}{inspect.signature(method)}")