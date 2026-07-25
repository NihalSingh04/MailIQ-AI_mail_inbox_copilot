from pydantic import BaseModel, Field
from typing import Any, Annotated
from langchain_core.messages import AnyMessage
from langgraph.graph.message import add_messages


class GraphState(BaseModel):
    # Conversation
    messages: Annotated[list[AnyMessage], add_messages] = Field(default_factory=list)
    query: str

    # Session Context
    collection_name: str | None = None
    chat_history: list[dict[str, Any]] = Field(default_factory=list)

    # Workflow
    classification: str | None = None
    retrieved_chunks: list[dict[str, Any]] = Field(default_factory=list)
    context: str = ""

    # Planner
    selected_agents: list[str] = Field(default_factory=list)
    agent_outputs: dict[str, str] = Field(default_factory=dict)

    # Final Response
    response: str = ""
    citations: list[dict[str, Any]] = Field(default_factory=list)

    # Miscellaneous
    metadata: dict[str, Any] = Field(default_factory=dict)