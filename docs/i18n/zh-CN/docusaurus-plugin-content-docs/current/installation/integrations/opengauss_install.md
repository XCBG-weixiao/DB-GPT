# openGauss

openGauss 是开源关系型数据库。Didata 通过
`Didata_ext.datasource.rdbms.conn_openGauss` 中的原生连接器提供支持。

### 安装依赖

openGauss 使用 PostgreSQL 兼容 driver 路径。

```bash
uv sync --all-packages \
--extra "base" \
--extra "datasource_postgres" \
--extra "rag" \
--extra "storage_chromadb" \
--extra "Didatas"
```

### 准备 openGauss

准备好 openGauss 实例后，启动 Didata WebServer：

```bash
uv run Didata start webserver --config configs/Didata-proxy-openai.toml
```

### openGauss 配置

在数据源 UI 或配置参数中填写：

- host
- port
- user
- password
- database
- schema
- driver (`postgresql+psycopg2`)

对应实现文件：

- `packages/Didata-ext/src/Didata_ext/datasource/rdbms/conn_openGauss.py`