from immich_drive.filesystem.VirtualDirectory import VirtualDirectory
from immich_drive.filesystem.VirtualFile import VirtualFile
from immich_drive.windows import Mount


mnt = Mount()
root = mnt.root

photos = VirtualDirectory("photos")
root.add_child(photos)

sample = VirtualFile("sample.txt", b"This is a sample photo placeholder.")
photos.add_child(sample)

documents = VirtualDirectory("documents")
root.add_child(documents)

example = VirtualFile("example.txt", b"This is an example document.")
documents.add_child(example)

hello = VirtualFile("hello.txt", b"Hello from my virtual filesystem!")
root.add_child(hello)


mnt.start()

