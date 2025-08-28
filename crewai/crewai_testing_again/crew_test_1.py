import os
from crewai import Agent, Task, Crew, Process, LLM
from crewai.knowledge.source.string_knowledge_source import StringKnowledgeSource
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
# from langchain_azure_ai.chat_models import AzureAIChatCompletionsModel
from openai import AzureOpenAI
from langchain_openai import AzureChatOpenAI


os.environ["OPENAI_API_VERSION"] = "2023-12-01-preview"
# Set the API type to `azure_ad`
os.environ["OPENAI_API_TYPE"] = "azure_ad"
# Set the API_KEY to the token from the Azure credential
os.environ["OPENAI_API_KEY"] = DefaultAzureCredential().get_token("api://ailab/Model.Access").token

# Create a knowledge source
content = "Users name is John. He is 30 years old and lives in San Francisco."
string_source = StringKnowledgeSource(content=content)

# Set up Azure OpenAI configuration
azure_endpoint = 'https://ct-enterprisechat-api.azure-api.net/'
api_version = "2023-12-01-preview"
deployment_name = 'gpt-4-turbo-preview'

token_provider = get_bearer_token_provider(
    DefaultAzureCredential(), "api://ailab/Model.Access"
)

# Method 1: Try with explicit api_key parameter set to dummy value
llm = AzureChatOpenAI(
    model="azure/gpt-4-turbo-preview",
    api_version='2024-10-01-preview',
    azure_ad_token_provider=token_provider,
    azure_endpoint="https://ct-enterprisechat-api.azure-api.net/"
   )


# Create an agent with the knowledge store
agent = Agent(
    role="About User",
    goal="You know everything about the user.",
    backstory="You are a master at understanding people and their preferences.",
    verbose=True,
    allow_delegation=False,
    llm=llm,
)

task = Task(
    description="Answer the following questions about the user: {question}",
    expected_output="An answer to the question.",
    agent=agent,
)

crew = Crew(
    agents=[agent],
    tasks=[task],
    verbose=True,
    process=Process.sequential,
    knowledge_sources=[string_source], # Enable knowledge by adding the sources here
    embedder={
        "provider": "azure",
        "config": {
            "model": "text-embedding-ada-002",
            "api_key": ""
        }
    }
)

result = crew.kickoff(inputs={"question": "What city does John live in and how old is he?"})