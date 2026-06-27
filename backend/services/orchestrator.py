from agents.query_classification_agent import classify_query

from agents.internship_agent import analyze_internship_emails
from agents.job_agent import analyze_job_email
from agents.meeting_agent import extract_meeting
from agents.task_agent import extract_tasks
from agents.summary_agent import summarize_email
from agents.search_agent import search_email

from rag.retriever import search_emails


AGENT_MAP = {
    "INTERNSHIP": analyze_internship_emails,
    "JOB": analyze_job_email,
    "MEETING": extract_meeting,
    "TASK": extract_tasks,
    "SUMMARY": summarize_email,
    "GENERAL": search_email,
}


def process_query(query_text: str, test_emails = None):

    # Step 1: Classify query
    query_category = classify_query(query_text)

    # Step 2: Retrieve relevant emails
    if test_emails is not None:
        emails = test_emails
    else:
        emails = search_emails(
            query=query_text,
            category=query_category
        )

    # Step 3: Select agent
    agent = AGENT_MAP.get(
        query_category
    )

    if agent is None:
        raise ValueError(
            f"No agent configured for category: {query_category}"
        )
    
    response = agent(
        query_text=query_text,
        email_list=emails
    )

    # Step 5: Return final response
    return {
        "query": query_text,
        "category": query_category,
        "response": response
    }