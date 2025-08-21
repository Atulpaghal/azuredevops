from azure.identity import ClientSecretCredential
from azure.keyvault.secrets import SecretClient
from azure.storage.blob import BlobServiceClient

# Auth parameters
tenant_id = "09e88e61-396b-47eb-937b-ee5b925907e0"
client_id = "4deb73a9-c54f-470f-ad99-2dff96ea8b88"
client_secret = "OOy8Q~CUEKxQTDsmpZGuX2YrovlfhkGwWukL1c0I"

# Authenticate
credential = ClientSecretCredential(
    tenant_id=tenant_id,
    client_id=client_id,
    client_secret=client_secret
)

# -------------------------------
# 🔐 Access Azure Key Vault
# -------------------------------
key_vault_name = "atul-keyvault-001"
key_vault_url = f"https://{key_vault_name}.vault.azure.net"

secret_client = SecretClient(vault_url=key_vault_url, credential=credential)

try:
    secret_name = "MySecret"  # Replace with actual secret name
    retrieved_secret = secret_client.get_secret(secret_name)
    print(f"[Key Vault] Secret '{retrieved_secret.name}': {retrieved_secret.value}")
except Exception as e:
    print(f"[Key Vault] Failed to retrieve secret: {e}")

# -------------------------------
# 📦 Access Azure Blob Storage
# -------------------------------
storage_account = "atulstorageabc123x"
account_url = f"https://{storage_account}.blob.core.windows.net"

blob_service_client = BlobServiceClient(account_url=account_url, credential=credential)

try:
    print("[Blob Storage] Containers:")
    containers = blob_service_client.list_containers()
    for container in containers:
        print(f"  - {container.name}")
except Exception as e:
    print(f"[Blob Storage] Failed to list containers: {e}")
