# OceanBase

OceanBase is a distributed SQL database supported by Didata through the native
connector in `Didata_ext.datasource.rdbms.conn_oceanbase`.

### Install Dependencies

OceanBase support is built on the OceanBase-compatible MySQL driver path already
used by the connector.

```bash
uv sync --all-packages \
--extra "base" \
--extra "rag" \
--extra "storage_chromadb" \
--extra "Didatas"
```

### Prepare OceanBase

Prepare an OceanBase instance and start the Didata webserver:

```bash
uv run Didata start webserver --config configs/Didata-proxy-openai.toml
```

### OceanBase Configuration

Use the datasource UI or configuration fields for:

- host
- port
- user
- password
- database
- driver (`mysql+ob`)

The OceanBase connector is implemented in:

- `packages/Didata-ext/src/Didata_ext/datasource/rdbms/conn_oceanbase.py`
