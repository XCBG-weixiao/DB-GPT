# OceanBase Vector RAG


In this example, we will show how to use the OceanBase Vector as in Didata RAG Storage. Using a graph database to implement RAG can, to some extent, alleviate the uncertainty and interpretability issues brought about by vector database retrieval.


### Install Dependencies

First, you need to install the `Didata OceanBase Vector storage` library.

```bash
uv sync --all-packages \
--extra "base" \
--extra "proxy_openai" \
--extra "rag" \
--extra "storage_obvector" \
--extra "Didatas"
````

### Prepare OceanBase Vector

Prepare OceanBase Vector database service, reference[OceanBase Vector](https://open.oceanbase.com/) .


### OceanBase Configuration

Set rag storage variables below in `configs/Didata-proxy-openai.toml` file, let Didata know how to connect to OceanBase Vector.

```
[rag.storage]
[rag.storage.vector]
type = "oceanbase"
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