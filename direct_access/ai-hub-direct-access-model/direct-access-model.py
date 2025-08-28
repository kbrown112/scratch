def get_ailab_bearer_token_provider():
   """
   Retrieves a bearer token provider for AI Lab model access using Azure credentials.
   
   The Azure credentials are loaded using the [DefaultAzureCredential](https://docs.microsoft.com/en-us/python/api/azure-identity/azure.identity.defaultazurecredential?view=azure-python) class from the [azure-identity](https://pypi.org/project/azure-identity/) package. See the documentation for the sequence of authentication methods used to try and obtain credentials.
   
   For local use, the recommended path is via SSO using the `azd auth login --scope api://ailab/Model.Access` command. This will store the credentials in the local cache and allow the DefaultAzureCredential to retrieve them.

   Returns:
       Callable: A token provider function that can be used to obtain bearer tokens.

   Example:
       token_provider = get_ailab_bearer_token_provider()
       token = token_provider()
   """
   from azure.identity import DefaultAzureCredential, get_bearer_token_provider as _get_bearer_token_provider 
   token_provider = _get_bearer_token_provider(
       DefaultAzureCredential(), "api://ailab/Model.Access"
   )    
   return token_provider

from openai import AzureOpenAI

client = AzureOpenAI(
   api_version='2024-10-01-preview',
   azure_ad_token_provider=get_ailab_bearer_token_provider(),
   azure_endpoint="https://ct-enterprisechat-api.azure-api.net/"
   )

user_input = input("Enter your message: ")

result = client.chat.completions.create(
   model="gpt-4o",
   messages=[
       {"role": "system", "content": "You are a helpful assistant. Give me a professional summary of two paragraphs using the following skills."},
       {"role": "user", "content": user_input},
   ],
)

# Get the response content
response_content = result.choices[0].message.content

# Split by double line breaks to get each paragraph separately (not individual lines)
response_paragraphs = response_content.split('\n\n')

# Remove empty paragraphs and strip whitespace
response_paragraphs = [paragraph.strip() for paragraph in response_paragraphs if paragraph.strip()]

# Now you can access each paragraph independently
# print("Full response:")
# print(response_content)
# print("\nSeparated paragraphs:")
for i, paragraph in enumerate(response_paragraphs):
    print(f"Paragraph {i}: {paragraph}")

print("_---------")
print(response_content)