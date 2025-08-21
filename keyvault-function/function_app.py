import azure.functions as func
import logging
from azure.identity import DefaultAzureCredential
from azure.keyvault.secrets import SecretClient

app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)

@app.function_name(name="GetSecretFunction")
@app.route(route="GetSecretFunction")
def get_secret_function(req: func.HttpRequest) -> func.HttpResponse:
    try:
        key_vault_url = "https://atul-keyvault-001.vault.azure.net/"
        credential = DefaultAzureCredential()
        client = SecretClient(vault_url=key_vault_url, credential=credential)

        secret = client.get_secret("MySecret")
        return func.HttpResponse(f"The secret value is: {secret.value}", status_code=200)

    except Exception as e:
        logging.exception("Error fetching secret")
        return func.HttpResponse(f"Error: {str(e)}", status_code=500)
