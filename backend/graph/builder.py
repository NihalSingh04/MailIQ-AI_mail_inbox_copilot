import sqlite3

from langgraph.checkpoint.sqlite import SqliteSaver
checkpointer = SqliteSaver(sqlite3.connect("mailiq_memory.db",check_same_thread=False))

from langgraph.graph import START, END, StateGraph
from graph.state import GraphState

from graph.router import route_query

from graph.nodes.classify import classify_node
from graph.nodes.response_generator_node import response_generator_node
from graph.nodes.retrieve import retrieve_node
from graph.nodes.context import context_node
from graph.nodes.planner import planner_node
from graph.nodes.internship import internship_node
from graph.nodes.job import job_node
from graph.nodes.meeting import meeting_node
from graph.nodes.task import task_node
from graph.nodes.summary import summary_node
from graph.nodes.search import search_node
from graph.nodes.dispatcher import dispatcher_node
from graph.nodes.citations import citation_node


workflow = StateGraph(GraphState)

workflow.add_node("classify", classify_node)
workflow.add_node("responsegenerator", response_generator_node)
workflow.add_node("dispatcher",dispatcher_node)
workflow.add_node("retrieve", retrieve_node)
workflow.add_node("context", context_node)
workflow.add_node("planner",planner_node)
workflow.add_node("internship", internship_node)
workflow.add_node("job", job_node)
workflow.add_node("meeting", meeting_node)
workflow.add_node("task", task_node)
workflow.add_node("summary", summary_node)
workflow.add_node("search", search_node)
workflow.add_node("citations",citation_node)

workflow.add_edge(START, "classify")
workflow.add_edge("classify", "retrieve")
workflow.add_edge("retrieve", "citations")
workflow.add_edge("citations","context")
workflow.add_edge("context","planner")
workflow.add_edge("planner","dispatcher")
workflow.add_edge("dispatcher","responsegenerator")
workflow.add_edge("responsegenerator",END)

mailiq_graph = workflow.compile(checkpointer=checkpointer)