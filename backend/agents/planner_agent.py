import json
import re

from core.config import GEMINI_MODEL_NAME
from core.gemini_llm import gemini_client
from core.prompts import PLANNER_PROMPT


def plan(
    query: str,
    context: str,
) -> list[str]:
    """
    Decide which specialized agents should answer the query.
    Returns a list of agent names.
    """

    response = gemini_client.models.generate_content(
        model=GEMINI_MODEL_NAME,
        contents=PLANNER_PROMPT.format(
            query=query,
            context=context,
        ),
    )

    try:
        # Extract the JSON object even if Gemini wraps it
        # inside markdown or explanatory text.
        match = re.search(
            r"\{.*\}",
            response.text,
            re.DOTALL,
        )

        if not match:
            print("Planner did not return JSON.")
            return []

        planner_output = json.loads(
            match.group()
        )

        agents = planner_output.get(
            "agents",
            []
        )

        # Normalize the output
        agents = [
            agent.strip().lower()
            for agent in agents
        ]


        print(agents)
        return agents

    except Exception as e:
        print(f"Planner Parsing Error: {e}")
        return []