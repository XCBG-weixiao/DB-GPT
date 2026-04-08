# Milvus RAG


In this example, we will show how to use the Milvus as in Didata RAG Storage. Using a graph database to implement RAG can, to some extent, alleviate the uncertainty and interpretability issues brought about by vector database retrieval.


### Install Dependencies

First, you need to install the `Didata milvus storage` library.

```bash
uv sync --all-packages \
--extra "base" \
--extra "proxy_openai" \
--extra "rag" \
--extra "storage_milvus" \
--extra "Didatas"
````

### Prepare Milvus

Prepare Milvus database service, reference-[Milvus Installation](https://milvus.io/docs/install_standalone-docker-compose.md) .


### TuGraph Configuration

Set rag storage variables below in `configs/Didata-proxy-openai.toml` file, let Didata know how to connect to Milvus.

```
[rag.storage]
[rag.storage.vector]
type = "Milvus"
uri = "127.0.0.1"
port = "19530"
#username="Didata"
#password=19530
```

Then run the following command to start the webserver:
```bash
uv run python packages/Didata-app/src/Didata_app/Didata_server.py --config configs/Didata-proxy-openai.toml
```

Optionally, you can also use the following command to start the webserver:
```bash
uv run python packages/Didata-app/src/Didata_app/Didata_server.py --config configs/Didata-proxy-openai.toml
```