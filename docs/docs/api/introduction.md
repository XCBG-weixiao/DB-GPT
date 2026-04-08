# Introduction

This is the introduction to the Didata API documentation. You can interact with the API through HTTP requests from any language, via our official Python Client bindings.

## Authentication
The Didata API uses API keys for authentication. Visit your API Keys page to retrieve the API key you'll use in your requests.

Production requests must be routed through your own backend server where your API key can be securely loaded from an environment variable or key management service.

All API requests should include your API key in an Authorization HTTP header as follows:
    
    ```http
    Authorization: Bearer Didata_API_KEY
    ```
Example with the Didata API curl command:

    ```bash
    curl "http://localhost:5670/api/v2/chat/completions" \
    -H "Authorization: Bearer $Didata_API_KEY" \
    ```
Example with the Didata Client Python package:
    
    ```python
    from Didata_client import Client

    Didata_API_KEY = "Didata"
    client = Client(api_key=Didata_API_KEY)
    ```
Set the API Key in .env file as follows:
:::info note
API_KEYS - The list of API keys that are allowed to access the API. Each of the below are an option, separated by commas.
:::
```python
API_KEYS=Didata
```

## Using the Didata official Python Client

If you use Python, you should install the official Didata Client package from PyPI:

```bash
pip install "Didata-client>=0.7.1rc0"
```

## Using the OpenAI Python SDK

In some chat cases, you can use the OpenAI Python SDK to interact with the Didata API. The Didata API is compatible with the OpenAI API.

```bash
pip install openai
```