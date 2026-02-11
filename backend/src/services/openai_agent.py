# backend/src/services/openai_agent.py
import os
import logging
from typing import List, Optional
from dotenv import load_dotenv

from langchain_openai import ChatOpenAI
from langchain.agents import AgentExecutor, create_react_agent
from langchain_core.prompts import PromptTemplate
from langchain_core.tools import Tool
from uuid import UUID

from backend.src.services.mcp_tools import MCPTool, AddTaskTool, ListTasksTool, CompleteTaskTool, DeleteTaskTool, UpdateTaskTool
from backend.src.database import get_session # To get a session for tools
from backend.src.config.agent_prompts import SYSTEM_PROMPT as AGENT_SYSTEM_PROMPT

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY environment variable is not set.")

log = logging.getLogger(__name__)

# Initialize the OpenAI Chat Model
llm = ChatOpenAI(model="gpt-4o", temperature=0, openai_api_key=OPENAI_API_KEY)

# List of MCP Tool classes (will be instantiated dynamically)
mcp_tool_classes: List[Type[MCPTool]] = [
    AddTaskTool,
    ListTasksTool,
    CompleteTaskTool,
    DeleteTaskTool,
    UpdateTaskTool,
    # SearchTaskTool # Add if a dedicated search tool is implemented
]

def convert_mcp_tool_to_langchain_tool(mcp_tool_class: Type[MCPTool], db_session: Session, user_id: UUID) -> Tool:
    """Converts an MCPTool class into a LangChain Tool, binding session and user_id."""
    mcp_tool_instance = mcp_tool_class() # Instantiate the MCPTool

    def _run_tool(**kwargs):
        # LangChain tools run synchronously by default.
        # This wrapper ensures the MCPTool's run method is called with proper session and user_id.
        return mcp_tool_instance.run(db_session, user_id, **kwargs)

    # LangChain Tool expects a Pydantic model for args_schema
    # Use mcp_tool_instance.args_schema directly, assuming it's a Pydantic model
    return Tool(
        name=mcp_tool_instance.name,
        description=mcp_tool_instance.description,
        func=_run_tool,
        args_schema=mcp_tool_instance.args_schema # Pydantic model for arguments
    )



# Initializing a basic agent. Tools will be added dynamically in T018.
class TodoAgent:
    def __init__(self):
        self.agent_executor: Optional[AgentExecutor] = None
        log.info("TodoAgent initialized. Agent executor not yet created.")

    def initialize_agent(self, tools: List[Tool]):
        prompt = PromptTemplate.from_template(AGENT_SYSTEM_PROMPT + "
{agent_scratchpad}")
        agent = create_react_agent(llm, tools, prompt)
        self.agent_executor = AgentExecutor(agent=agent, tools=tools, verbose=True, handle_parsing_errors=True)
        log.info("TodoAgent executor created with provided tools.")

todo_agent = TodoAgent()

if __name__ == "__main__":
    print("OpenAI Agent setup is ready. Agent is not yet initialized with tools.")
