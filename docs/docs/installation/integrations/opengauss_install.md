# openGauss

openGauss is an open-source relational database supported by Didata through the
native connector in `Didata_ext.datasource.rdbms.conn_openGauss`.

### Install Dependencies

openGauss uses the PostgreSQL-compatible driver path.

```bash
uv sync --all-packages \
--extra "base" \
--extra "datasource_postgres" \
--extra "rag" \
--extra "storage_chromadb" \
--extra "Didatas"
```

### Prepare openGauss

Prepare an openGauss instance and start the Didata webserver:

```bash
uv run Didata start webserver --config configs/Didata-proxy-openai.toml
```

### openGauss Configuration

Use the datasource UI or configuration fields for:

- host
- port
- user
- password
- database
- schema
- driver (`postgresql+psycopg2`)

The openGauss connector is implemented in:

- `packages/Didata-ext/src/Didata_ext/datasource/rdbms/conn_openGauss.py`