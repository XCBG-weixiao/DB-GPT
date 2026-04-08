# MySQL

MySQL is a widely used open-source relational database system. Didata includes a
native MySQL datasource connector in `Didata_ext.datasource.rdbms.conn_mysql`.

### Install Dependencies

First, install the MySQL datasource dependency set.

```bash
uv sync --all-packages \
--extra "base" \
--extra "datasource_mysql" \
--extra "rag" \
--extra "storage_chromadb" \
--extra "Didatas"
```

### Prepare MySQL

Prepare a MySQL service and database, then start the Didata webserver:

```bash
uv run Didata start webserver --config configs/Didata-proxy-openai.toml
```

Optionally:

```bash
uv run python packages/Didata-app/src/Didata_app/Didata_server.py --config configs/Didata-proxy-openai.toml
```

### MySQL Configuration

Use the datasource UI or configuration fields for:

- host
- port
- user
- password
- database
- driver (`mysql+pymysql`)

The MySQL connector is implemented in:

- `packages/Didata-ext/src/Didata_ext/datasource/rdbms/conn_mysql.py`
