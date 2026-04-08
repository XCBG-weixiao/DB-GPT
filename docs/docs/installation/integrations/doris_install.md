# Apache Doris

Apache Doris is a real-time analytical data warehouse supported by Didata through
the native connector in `Didata_ext.datasource.rdbms.conn_doris`.

### Install Dependencies

Doris uses the MySQL-compatible driver path.

```bash
uv sync --all-packages \
--extra "base" \
--extra "datasource_mysql" \
--extra "rag" \
--extra "storage_chromadb" \
--extra "Didatas"
```

### Prepare Apache Doris

Prepare a Doris instance and start the Didata webserver:

```bash
uv run Didata start webserver --config configs/Didata-proxy-openai.toml
```

### Apache Doris Configuration

Use the datasource UI or configuration fields for:

- host
- port
- user
- password
- database
- driver (`mysql+pymysql`)

The Doris connector is implemented in:

- `packages/Didata-ext/src/Didata_ext/datasource/rdbms/conn_doris.py`
