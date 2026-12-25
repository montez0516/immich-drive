from requests import Session
from urllib.parse import urljoin

class ImmichClient:
    def __init__(self, server_url : str, api_key : str):
        self._api_key = api_key
        self._url = server_url
        self._session = Session()
        self._session.headers = {
            "x-api-key":self._api_key,
            "Accept":"application/json",
            "Content-Type":"application/json"
        }
        self._auth = False
        self.authenticate()

    def endpoint(self, endpoint : str):
        url = urljoin(self._url, endpoint)
        return url

    def authenticate(self):
        with self._session.get(self.endpoint("auth/status")) as status:
            if status.status_code == 200:
                self._auth = True

    def get_assets(self, size : int = 10) -> list[dict]:
        with self._session.post(self.endpoint("search/metadata"), json={"size":size ,"withExif":True}) as assets:
            if assets.status_code != 200:
                print(assets.content)
                return []

            return assets.json()["assets"]["items"]

    def get_asset_content(self, id : str, offset : int, length : int) -> bytes:
        with self._session.get(self.endpoint(f"assets/{id}/original"), headers={"Range":f"bytes={offset}-{(offset + length) - 1}"}) as asset:
            asset.raise_for_status()
            content = asset.content
            return content
    def get_asset_thumbnail(self, id : str):
        with self._session.get(self.endpoint(f"assets/{id}/thumbnail")) as thmb:
            thmb.raise_for_status()
            return thmb.content