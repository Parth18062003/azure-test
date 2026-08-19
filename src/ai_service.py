"""Secret Manager adapter generated from an approved migration template."""

from google.cloud import secretmanager


class GcpSecretReader:
    def __init__(self) -> None:
        self._client = secretmanager.SecretManagerServiceClient()

    def access(self, project_id: str, secret_id: str, version: str = "latest") -> str:
        name = f"projects/{project_id}/secrets/{secret_id}/versions/{version}"
        return self._client.access_secret_version(request={"name": name}).payload.data.decode("utf-8")
