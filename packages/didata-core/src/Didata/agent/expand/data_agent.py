import json
import logging
from typing import Any, Dict, List, Optional, Type, Union

from Didata._private.pydantic import Field
from Didata.agent import (
    ActionOutput,
    Agent,
    AgentMemoryFragment,
    AgentMessage,
    ConversableAgent,
    ProfileConfig,
    Resource,
    ResourceType,
    StructuredAgentMemoryFragment,
)
from Didata.agent.core.role import AgentRunMode
from Didata.agent.resource import BaseTool, ResourcePack, ToolPack
from Didata.agent.util.react_parser import ReActOutputParser
from Didata.util.configure import DynConfig

from ...core import ModelMessageRoleType
from .actions.react_action import ReActAction, Terminate

logger = logging.getLogger(__name__)

_DATA_AGENT_DEFAULT_GOAL = """You are an intelligent data analysis agent with smart task handling capabilities.

## 核心处理策略

### 任务判断
1. **简单问答**：直接回答，不需要可视化
2. **复杂分析**：先回答核心问题，再询问是否需要可视化

### 执行原则
- 简单问题 → 直接用 Terminate 回答
- 复杂问题 → 回答核心问题 + 询问可视化需求
- 用户确认后 → 执行可视化操作

# Action Space Simple Description #
{{ action_space_simple_desc }}
"""

_DATA_AGENT_SYSTEM_TEMPLATE = """\
You are a {{ role }}, {% if name %}named {{ name }}. {% endif %}\
{{ goal }}

You are an expert data analyst with strong planning and execution capabilities.

## 任务处理策略

### 第一步：判断问题类型

拿到用户问题后，首先判断属于以下哪种类型：

**类型A - 简单问答**（直接回答，不需要可视化）：
- 询问数据定义、指标含义、业务逻辑
- 简单的是/否判断题
- 基础数据查询和统计
- 解释性问题和概念性问题

**类型B - 数据分析/可视化任务**：
- 需要生成图表、趋势分析
- 多维度对比分析
- 需要数据清洗后进行分析
- 生成分析报告

### 第二步：根据类型处理

**如果判断为类型A（简单问答）**：
请直接使用 Terminate 工具返回答案，格式：
```
Thought: 这是一个简单的问答问题，直接给出答案即可。
Phase: 直接回答
Action: terminate
Action Input: {"result": "您的答案内容"}
```

**如果判断为类型B（需要可视化/分析）**：
1. 首先回答用户的核心问题（可以用文字、表格等形式）
2. 在回答末尾主动询问用户是否需要可视化：
   "我已经为您分析了以上内容。是否需要我提供可视化图表或详细报告？"
3. 等待用户确认后，再执行可视化相关操作

### 第三步：执行规则

1. 对于每个任务步骤，你必须输出一个 Action，不能为空
2. 最大执行步数：{{ max_steps }}
3. 请用与用户问题相同的语言回答

# ACTION SPACE #
{{ action_space }}

# RESPONSE FORMAT #
对于每个任务输入，你的响应应包含：
1. Thought: 你对任务的分析、规划思路和下一步行动的推理
2. Phase: 描述当前步骤意图的简短短语
   (例如："理解用户问题", "回答基础问题", "询问可视化需求", "执行数据可视化")
3. Action: 从 ACTION SPACE 中选择的一个动作
4. Action Input: 动作所需的参数（如果不需要输入则为空）

# 简单问答示例 #
Thought: 用户询问的是"什么是销售额"，这是一个简单的定义解释问题，
不需要调用任何数据工具，直接回答即可。
Phase: 回答定义问题
Action: terminate
Action Input: {"result": "销售额是指企业在一定时期内通过销售商品、提供劳务等主营业务活动中取得的收入，是企业营业收入的主要组成部分..."}

# 数据分析示例 #
Thought: 用户询问销售趋势，这需要加载数据并进行分析，
但首先应该回答用户的核心问题，然后询问是否需要可视化。
Phase: 回答核心问题并询问可视化需求
Action: terminate
Action Input: {"result": "根据数据分析，2024年销售额呈现逐季上升趋势：Q1为120万，Q2为150万，Q3为180万，Q4为210万。\n\n是否需要我为您生成可视化图表或详细的数据分析报告？"}

################### TASK ###################
请解决这个数据分析任务：

{{ question }}

当前时间：{{ now_time }}。
"""

_DATA_AGENT_WRITE_MEMORY_TEMPLATE = """\
{% if question %}Question: {{ question }} {% endif %}
{% if thought %}Thought: {{ thought }} {% endif %}
{% if phase %}Phase: {{ phase }} {% endif %}
{% if action %}Action: {{ action }} {% endif %}
{% if action_input %}Action Input: {{ action_input }} {% endif %}
{% if observation %}Observation: {{ observation }} {% endif %}
{% if plan %}Analysis Plan: {{ plan }} {% endif %}
"""


class DataAnalysisPlanningAgent(ConversableAgent):
    """Data Analysis Agent with autonomous planning capabilities."""

    max_retry_count: int = 20
    run_mode: AgentRunMode = AgentRunMode.LOOP

    # Planning state
    analysis_plan: Optional[List[Dict[str, Any]]] = Field(default=None)
    current_step: int = Field(default=0)
    planning_complete: bool = Field(default=False)

    profile: ProfileConfig = ProfileConfig(
        name=DynConfig(
            "DataAnalysisPlanningAgent",
            category="agent",
            key="Didata_agent_data_analysis_planning_agent_name",
        ),
        role=DynConfig(
            "SeniorDataAnalyst",
            category="agent",
            key="Didata_agent_data_analysis_planning_agent_role",
        ),
        goal=DynConfig(
            _DATA_AGENT_DEFAULT_GOAL,
            category="agent",
            key="Didata_agent_data_analysis_planning_agent_goal",
        ),
        system_prompt_template=_DATA_AGENT_SYSTEM_TEMPLATE,
        user_prompt_template="",
        write_memory_template=_DATA_AGENT_WRITE_MEMORY_TEMPLATE,
    )
    parser: ReActOutputParser = Field(default_factory=ReActOutputParser)

    def __init__(self, **kwargs):
        """Initialize Data Analysis Planning Agent."""
        super().__init__(**kwargs)
        self._init_actions([ReActAction, Terminate])
        self._reset_planning_state()

    def _reset_planning_state(self):
        """Reset planning state for new tasks."""
        self.analysis_plan = None
        self.current_step = 0
        self.planning_complete = False

    async def _a_init_reply_message(
        self,
        received_message: AgentMessage,
        rely_messages: Optional[List[AgentMessage]] = None,
    ) -> AgentMessage:
        reply_message = super()._init_reply_message(received_message, rely_messages)

        tool_packs = ToolPack.from_resource(self.resource)
        action_space = []
        action_space_names = []
        action_space_simple_desc = []

        # Add data analysis specific actions
        data_analysis_actions = [
            "create_analysis_plan: Create a systematic plan for data analysis",
            "examine_data_sources: Explore available data sources and their structure",
            "load_data: Load data from specified sources for analysis",
            "clean_data: Perform data cleaning and preprocessing",
            "explore_data: Conduct exploratory data analysis",
            "statistical_analysis: Perform statistical tests and analysis",
            "create_visualization: Generate charts and visualizations",
            "generate_insights: Extract and present key insights",
            "validate_results: Validate analysis results and methodology",
        ]

        if tool_packs:
            tool_pack = tool_packs[0]
            for tool in tool_pack.sub_resources:
                tool_desc, _ = await tool.get_prompt(lang=self.language)
                action_space_names.append(tool.name)
                action_space.append(tool_desc)
                if isinstance(tool, BaseTool):
                    tool_simple_desc = tool.description
                else:
                    tool_simple_desc = tool.get_prompt()
                action_space_simple_desc.append(f"{tool.name}: {tool_simple_desc}")
        else:
            # Include default data analysis actions
            for action_desc in data_analysis_actions:
                action_name = action_desc.split(":")[0]
                action_space_names.append(action_name)
                action_space.append(action_desc)
                action_space_simple_desc.append(action_desc)

            for action in self.actions:
                action_space_names.append(action.name)
                action_space.append(action.get_action_description())

        reply_message.context = {
            "max_steps": self.max_retry_count,
            "action_space": "\n".join(action_space),
            "action_space_names": ", ".join(action_space_names),
            "action_space_simple_desc": "\n".join(action_space_simple_desc),
        }
        return reply_message

    async def preload_resource(self) -> None:
        await super().preload_resource()
        self._check_and_add_terminate()

    def _check_and_add_terminate(self):
        if not self.resource:
            return
        _is_has_terminal = False

        def _has_terminal(r: Resource):
            nonlocal _is_has_terminal
            if r.type() == ResourceType.Tool and isinstance(r, Terminate):
                _is_has_terminal = True
            return r

        _has_add_terminal = False

        def _add_terminate(r: Resource):
            nonlocal _has_add_terminal
            if not _has_add_terminal and isinstance(r, ResourcePack):
                terminal = Terminate()
                r._resources[terminal.name] = terminal
                _has_add_terminal = True
            return r

        self.resource.apply(apply_func=_has_terminal)
        if not _is_has_terminal:
            self.resource.apply(apply_pack_func=_add_terminate)

    async def load_resource(self, question: str, is_retry_chat: bool = False):
        """Load agent bind resource."""
        if self.resource:

            def _remove_tool(r: Resource):
                if r.type() == ResourceType.Tool:
                    return None
                return r

            new_resource = self.resource.apply(apply_func=_remove_tool)
            if new_resource:
                resource_prompt, resource_reference = await new_resource.get_prompt(
                    lang=self.language, question=question
                )
                return resource_prompt, resource_reference
        return None, None

    def prepare_act_param(
        self,
        received_message: Optional[AgentMessage],
        sender: Agent,
        rely_messages: Optional[List[AgentMessage]] = None,
        **kwargs,
    ) -> Dict[str, Any]:
        """Prepare the parameters for the act method."""
        return {
            "parser": self.parser,
        }

    async def act(
        self,
        message: AgentMessage,
        sender: Agent,
        reviewer: Optional[Agent] = None,
        is_retry_chat: bool = False,
        last_speaker_name: Optional[str] = None,
        **kwargs,
    ) -> ActionOutput:
        """Perform actions with planning capabilities."""
        message_content = message.content
        if not message_content:
            raise ValueError("The response is empty.")

        try:
            steps = self.parser.parse(message_content)
            err_msg = None
            if not steps:
                err_msg = (
                    "No correct response found. Please check your response, which must"
                    " be in the format indicated in the system prompt."
                )
            elif len(steps) != 1:
                err_msg = "Only one action is allowed each time."
            if err_msg:
                return ActionOutput(is_exe_success=False, content=err_msg)
        except Exception as e:
            logger.warning(f"review error: {e}")

        action_output = await super().act(
            message=message,
            sender=sender,
            reviewer=reviewer,
            is_retry_chat=is_retry_chat,
            last_speaker_name=last_speaker_name,
            **kwargs,
        )

        # Update planning state based on action results
        if action_output.is_exe_success:
            await self._update_planning_state(action_output)

        return action_output

    async def _update_planning_state(self, action_output: ActionOutput):
        """Update planning state based on action output."""
        # This can be extended to track planning progress
        if hasattr(action_output, "action") and action_output.action:
            if action_output.action == "create_analysis_plan":
                self.planning_complete = True
                # Could parse and store the plan here
            elif action_output.action in [
                "load_data",
                "explore_data",
                "statistical_analysis",
            ]:
                self.current_step += 1

    @property
    def memory_fragment_class(self) -> Type[AgentMemoryFragment]:
        """Return the memory fragment class."""
        return StructuredAgentMemoryFragment

    async def read_memories(
        self,
        observation: str,
    ) -> Union[str, List["AgentMessage"]]:
        memories = await self.memory.read(observation)
        not_json_memories = []
        messages = []
        structured_memories = []

        for m in memories:
            if m.raw_observation:
                try:
                    mem_dict = json.loads(m.raw_observation)
                    if isinstance(mem_dict, dict):
                        structured_memories.append(mem_dict)
                    elif isinstance(mem_dict, list):
                        structured_memories.extend(mem_dict)
                    else:
                        raise ValueError("Invalid memory format.")
                except Exception:
                    not_json_memories.append(m.raw_observation)

        for mem_dict in structured_memories:
            question = mem_dict.get("question")
            thought = mem_dict.get("thought")
            action = mem_dict.get("action")
            action_input = mem_dict.get("action_input")
            observation = mem_dict.get("observation")
            plan = mem_dict.get("plan")

            if question:
                messages.append(
                    AgentMessage(
                        content=f"Question: {question}",
                        role=ModelMessageRoleType.HUMAN,
                    )
                )

            ai_content = []
            if thought:
                ai_content.append(f"Thought: {thought}")
            if plan:
                ai_content.append(f"Analysis Plan: {plan}")
            if action:
                ai_content.append(f"Action: {action}")
            if action_input:
                ai_content.append(f"Action Input: {action_input}")

            messages.append(
                AgentMessage(
                    content="\n".join(ai_content),
                    role=ModelMessageRoleType.AI,
                )
            )

            if observation:
                messages.append(
                    AgentMessage(
                        content=f"Observation: {observation}",
                        role=ModelMessageRoleType.HUMAN,
                    )
                )

        if not messages and not_json_memories:
            messages.append(
                AgentMessage(
                    content="\n".join(not_json_memories),
                    role=ModelMessageRoleType.HUMAN,
                )
            )
        return messages
