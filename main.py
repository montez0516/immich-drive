import os
from immich_drive.immich import ImmichClient
from immich_drive.windows import Mount
from immich_drive.filesystem import VirtualFile
from immich_drive.immich import convert_heic
import random
api = os.getenv("IMMICH_URL")
api_key = os.getenv("IMMICH_KEY")

client = ImmichClient(api, api_key)
mnt = Mount()
root = mnt.root

assets = client.get_assets(96)


for asset in assets:
    asset_file = VirtualFile(asset["originalFileName"], b'')
    asset_file.metadata.size = asset["exifInfo"]["fileSizeInByte"]
    asset_file.set_read_callback(lambda offset, length, id=asset["id"]: client.get_asset_content(id, offset, length))
    try:
        root.add_child(asset_file)
    except FileExistsError as exc:
        f, e = os.path.splitext(asset["originalFileName"])
        n = f + f"({random.randint(1, 99)})" + e
        asset_file._name = n
        root.add_child(asset_file)

mnt.start()