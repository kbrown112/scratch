from azure.identity import DefaultAzureCredential, get_bearer_token_provider, AzureCliCredential
from openai import AzureOpenAI
import requests
sdk_api_version = "2023-12-01-preview"
sdk_base_url = 'https://ct-enterprisechat-api.azure-api.net/aoai/deployments/gpt-4-turbo-preview/'
token_provider = get_bearer_token_provider(
    DefaultAzureCredential(), "api://ailab/Model.Access"
)
# AzureOpenAI SDK setup
client = AzureOpenAI(
    api_version=sdk_api_version,
    base_url=sdk_base_url,
    azure_ad_token_provider=token_provider,
)
# SDK call: Making a chat completion request via AzureOpenAI SDK
response = client.chat.completions.create(
    model='gpt-4-turbo-preview',
    messages=[{"role": "user", "content": "What is this imag: https://upload.wikimedia.org/wikipedia/commons/thumb/d/dd/Gfp-wisconsin-madison-the-nature-boardwalk.jpg/2560px-Gfp-wisconsin-madison-the-nature-boardwalk.jpg"}]
)
print(response.choices[0].message.content)


# Direct REST API call setup
token = token_provider()
headers = {
    "Content-Type": "application/json",
    "api-version": sdk_api_version,
    "Authorization": f"Bearer {token}"
}