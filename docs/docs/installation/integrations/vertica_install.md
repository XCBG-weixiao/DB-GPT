# Vertica

Vertica is an analytical SQL data warehouse supported by Didata through the native
connector in `Didata_ext.datasource.rdbms.conn_vertica`.

### Install Dependencies

Install the Vertica datasource extra.

```bash
uv sync --all-packages \
--extra "base" \
--extra "datasource_vertica" \
--extra "rag" \
--extra "storage_chromadb" \
--extra "Didatas"
```

### Prepare Vertica

Prepare a Vertica instance and start the Didata webserver:

```bash
uv run Didata start webserver --config configs/Didata-proxy-openai.toml
```

### Vertica Configuration

Use the datasource UI or configuration fields for:

- host
- port
- user
- password
- database
- driver (`vertica+vertica_python`)

The Vertica connector is implemented in:

- `packages/Didata-ext/src/Didata_ext/datasource/rdbms/conn_vertica.py`
