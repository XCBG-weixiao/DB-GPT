"""Import all models to make sure they are registered with SQLAlchemy."""

from Didata.model.cluster.registry_impl.db_storage import ModelInstanceEntity
from Didata.storage.chat_history.chat_history_db import (
    ChatHistoryEntity,
    ChatHistoryMessageEntity,
)
from Didata_app.openapi.api_v1.feedback.feed_back_db import ChatFeedBackEntity
from Didata_app.share.models import ShareLinkEntity
from Didata_serve.agent.app.recommend_question.recommend_question import (
    RecommendQuestionEntity,
)
from Didata_serve.agent.hub.db.my_plugin_db import MyPluginEntity
from Didata_serve.agent.hub.db.plugin_hub_db import PluginHubEntity
from Didata_serve.datasource.manages.connect_config_db import ConnectConfigEntity
from Didata_serve.evaluate.db.benchmark_db import BenchmarkSummaryEntity
from Didata_serve.file.models.models import ServeEntity as FileServeEntity
from Didata_serve.flow.models.models import ServeEntity as FlowServeEntity
from Didata_serve.flow.models.models import VariablesEntity as FlowVariableEntity
from Didata_serve.prompt.models.models import ServeEntity as PromptManageEntity
from Didata_serve.rag.models.chunk_db import DocumentChunkEntity
from Didata_serve.rag.models.document_db import KnowledgeDocumentEntity
from Didata_serve.rag.models.models import KnowledgeSpaceEntity

_MODELS = [
    PluginHubEntity,
    FileServeEntity,
    MyPluginEntity,
    PromptManageEntity,
    KnowledgeSpaceEntity,
    KnowledgeDocumentEntity,
    DocumentChunkEntity,
    ChatFeedBackEntity,
    ConnectConfigEntity,
    ChatHistoryEntity,
    ChatHistoryMessageEntity,
    ModelInstanceEntity,
    FlowServeEntity,
    RecommendQuestionEntity,
    FlowVariableEntity,
    BenchmarkSummaryEntity,
    ShareLinkEntity,
]
