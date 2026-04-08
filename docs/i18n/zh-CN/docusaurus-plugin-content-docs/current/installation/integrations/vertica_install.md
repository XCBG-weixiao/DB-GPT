# Vertica

Vertica 是分析型 SQL 数据仓库。Didata 通过
`Didata_ext.datasource.rdbms.conn_vertica` 中的原生连接器提供支持。

### 安装依赖

安装 Vertica 数据源扩展：

```bash
uv sync --all-packages \
--extra "base" \
--extra "datasource_vertica" \
--extra "rag" \
--extra "storage_chromadb" \
--extra "Didatas"
```

### 准备 Vertica

准备好 Vertica 实例后，启动 Didata WebServer：

```bash
uv run Didata start webserver --config configs/Didata-proxy-openai.toml
```

### Vertica 配置

在数据源 UI 或配置参数中填写：

- host
- port
- user
- password
- database
- driver (`vertica+vertica_python`)

对应实现文件：

- `packages/Didata-ext/src/Didata_ext/datasource/rdbms/conn_vertica.py`
