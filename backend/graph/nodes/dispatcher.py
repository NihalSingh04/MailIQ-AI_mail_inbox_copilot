from graph.state import GraphState

from agents.internship_agent import analyze_internship_emails as internship_agent
from agents.job_agent import analyze_job_emails as job_agent
from agents.meeting_agent import analyze_meeting_emails as meeting_agent
from agents.task_agent import analyze_task_emails as task_agent
from agents.summary_agent import summarize_email as summary_agent
from agents.search_agent import search_email as search_agent
from langchain_core.messages import AIMessage


AGENT_MAP = {
    "internship": internship_agent,
    "job": job_agent,
    "meeting": meeting_agent,
    "task": task_agent,
    "summary": summary_agent,
    "search": search_agent,
}


def dispatcher_node(state: GraphState) -> GraphState:

    print("Running Dispatcher Node")
    print("Before:", len(state.messages))
    for agent_name in state.selected_agents:

        agent = AGENT_MAP.get(agent_name)

        if agent is None:
            continue

        print(f"Executing {agent_name} agent")

        state.agent_outputs[agent_name] = agent(
            query=state.query,
            context=state.context,
        )

    print("After:", len(state.messages))

    return {
        "agent_outputs": state.agent_outputs,
    }