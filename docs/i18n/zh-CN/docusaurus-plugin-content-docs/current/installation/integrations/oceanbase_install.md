# OceanBase

OceanBase 是分布式 SQL 数据库，Didata 通过
`Didata_ext.datasource.rdbms.conn_oceanbase` 中的原生连接器提供支持。

### 安装依赖

OceanBase 连接器基于与 MySQL 兼容的 OceanBase driver 路径。

```bash
uv sync --all-packages \
--extra "base" \
--extra "rag" \
--extra "storage_chromadb" \
--extra "Didatas"
```

### 准备 OceanBase

准备好 OceanBase 实例后，启动 Didata WebServer：

```bash
uv run Didata start webserver --config configs/Didata-proxy-openai.toml
```

### OceanBase 配置

在数据源 UI 或配置参数中填写：

- host
- port
- user
- password
- database
- driver (`mysql+ob`)

对应实现文件：

- `packages/Didata-ext/src/Didata_ext/datasource/rdbms/conn_oceanbase.py`
