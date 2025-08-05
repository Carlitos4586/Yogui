import hvac

class VaultClient:
    def __init__(self, url="http://localhost:8200", token="root"):
        self.client = hvac.Client(url=url, token=token)
        if not self.client.is_authenticated():
            raise Exception("Vault authentication failed")

    def get_secret(self, path, key):
        secret = self.client.secrets.kv.v2.read_secret_version(path=path)
        return secret['data']['data'].get(key)

# Ejemplo de uso:
if __name__ == "__main__":
    vault = VaultClient()
    user = vault.get_secret("postgres", "POSTGRES_USER")
    password = vault.get_secret("postgres", "POSTGRES_PASSWORD")
    print(f"Usuario: {user}, Contraseña: {password}")
