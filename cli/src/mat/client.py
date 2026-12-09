import sys

import requests

from mat.config import get_api_url, load_token


REQUEST_TIMEOUT = 30  # seconds


class APIClient:
    def __init__(self):
        self.base_url = get_api_url()
        self.token = load_token()

    @property
    def headers(self) -> dict:
        h = {"Content-Type": "application/json"}
        if self.token:
            h["Authorization"] = f"Bearer {self.token}"
        return h

    def _handle_response(self, resp: requests.Response) -> dict | list | None:
        if resp.status_code == 204:
            return None
        if resp.status_code == 401:
            from rich.console import Console
            Console(stderr=True).print("[red]Not authenticated. Run: mat login[/red]")
            sys.exit(1)
        if resp.status_code >= 400:
            from rich.console import Console
            detail = resp.json().get("detail", resp.text) if resp.headers.get("content-type", "").startswith("application/json") else resp.text
            Console(stderr=True).print(f"[red]Error {resp.status_code}: {detail}[/red]")
            sys.exit(1)
        return resp.json()

    def get(self, path: str, params: dict | None = None) -> dict | list | None:
        resp = requests.get(f"{self.base_url}{path}", headers=self.headers, params=params, timeout=REQUEST_TIMEOUT)
        return self._handle_response(resp)

    def post(self, path: str, json: dict | None = None) -> dict | list | None:
        resp = requests.post(f"{self.base_url}{path}", headers=self.headers, json=json, timeout=REQUEST_TIMEOUT)
        return self._handle_response(resp)

    def put(self, path: str, json: dict | None = None) -> dict | list | None:
        resp = requests.put(f"{self.base_url}{path}", headers=self.headers, json=json, timeout=REQUEST_TIMEOUT)
        return self._handle_response(resp)

    def delete(self, path: str) -> dict | list | None:
        resp = requests.delete(f"{self.base_url}{path}", headers=self.headers, timeout=REQUEST_TIMEOUT)
        return self._handle_response(resp)


def get_client() -> APIClient:
    return APIClient()
