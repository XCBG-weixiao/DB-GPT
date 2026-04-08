# StarRocks

StarRocks is a high-performance analytical database supported by Didata through
the native connector in `Didata_ext.datasource.rdbms.conn_starrocks`.

### Install Dependencies

Install the base dependency set and the StarRocks SQLAlchemy driver required by
your environment.

```bash
uv sync --all-packages \
--extra "base" \
--extra "rag" \
--extra "storage_chromadb" \
--extra "Didatas"
```

### Prepare StarRocks

Prepare a StarRocks instance and start the Didata webserver:

```bash
uv run Didata start webserver --config configs/Didata-proxy-openai.toml
```

### StarRocks Configuration

Use the datasource UI or configuration fields for:

- host
- port
- user
- password
- database
- driver (`starrocks`)

The StarRocks connector is implemented in:

- `packages/Didata-ext/src/Didata_ext/datasource/rdbms/conn_starrocks.py`
