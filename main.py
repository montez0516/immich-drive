import os
from immich_drive.immich import ImmichClient
from immich_drive.windows import Mount
from immich_drive.filesystem import VirtualFile, handle_existing_filename
import json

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
        count = 1
        while True:
            new_name = handle_existing_filename(asset["originalFileName"], count)
            asset_file._name = new_name
            try:
                root.add_child(asset_file)
                break
            except FileExistsError as e:
                count += 1

mnt.start()
