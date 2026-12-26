from requests import Session
from urllib.parse import urljoin
import time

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
        self._stats = {
            "http_reqs":0,
            "total_bytes":0,
            "request_sizes":[],
            "response_times":[],
            "byte_ranges":[]
        }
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
        start = time.perf_counter()
        with self._session.get(self.endpoint(f"assets/{id}/original"), headers={"Range":f"bytes={offset}-{(offset + length) - 1}"}) as asset:
            asset.raise_for_status()
            elapsed = time.perf_counter() - start
            self._stats["http_reqs"] += 1
            self._stats["total_bytes"] += length
            self._stats["request_sizes"].append(length)
            self._stats["response_times"].append(elapsed)
            self._stats["byte_ranges"].append(f"{offset}-{(offset + length) - 1}")
            content = asset.content
            return content