"""
this route is responsible for bringing everything into the storage, the mails, create the embeddings ,
store them in vector database
"""

from fastapi import APIRouter,Request
from fastapi.responses import RedirectResponse
from httpx import request

from services.inbox_service import sync_inbox

from agents.summary_agent import summarize_email
from agents.task_agent import extract_tasks
from agents.meeting_agent import extract_meeting
from agents.internship_agent import analyze_internship_email
from agents.job_agent import analyze_job_email
from agents.email_classisfication_agent import classify_email

from models.email import Email
from models.summary import SummaryResponse
from models.task import TaskResponse
from models.meetings import MeetingResponse
from models.internship import InternshipResponse
from models.job import JobResponse
from models.email_classification import ClassificationResponse

from gmail.oauth_service import create_google_flow,oauth_store,current_credentials
from gmail.fetch_gmails import fetch_recent_emails

router=APIRouter(
    prefix="/inbox",
    tags=["Inbox"]
)


@router.get("/auth/login")
def login(request:Request):
    flow = create_google_flow()
    authorization_url, state = flow.authorization_url(
        access_type="offline",
        include_granted_scopes="true"
    )
    print("STATE CREATED:", state)

    oauth_store[state] = {
        "code_verifier": flow.code_verifier
    }

    print("STORE:", oauth_store)

    return RedirectResponse(
        url=authorization_url
    )



@router.get("/auth/callback")
def callback(request: Request):
    global current_credentials
    state = request.query_params.get("state")

    print("STATE RECEIVED:", state)
    print("STORE:", oauth_store)
    flow = create_google_flow()
    flow.oauth2session._state=state
    flow.code_verifier=oauth_store[state]["code_verifier"]

    flow.fetch_token(
        authorization_response=str(request.url)
    )
    credentials = flow.credentials
    current_credentials=credentials

    return "Login Successul"


@router.get("/email",response_model=list[Email])
def get_emails(max_result:int=20):
    if(current_credentials==None):
        return{
            "Failed"
            "Please login first"
        }
    
    # emails=fetch_recent_emails(current_credentials,max_results=20)
    # return emails

    return sync_inbox(current_credentials);


@router.post("/classify",response_model=ClassificationResponse)
def classify(payload: Email):
    category = classify_email(
        payload.email
    )
    return ClassificationResponse(
        category=category
    )


@router.post("/summarize",response_model=SummaryResponse)
def summary(payload:Email):
    summary=summarize_email(
        payload.email
    )
    return SummaryResponse(
        summary=summary
    )

@router.post("/tasks",response_model=TaskResponse)
def tasks(payload: Email):
    tasks = extract_tasks(
        payload.email
    )
    return TaskResponse(
        tasks=[tasks]
    )

@router.post(
    "/meetings",
    response_model=MeetingResponse
)
def meetings(payload: Email):
    meeting_details = extract_meeting(
        payload.email
    )
    return MeetingResponse(
        meeting_details=meeting_details
    )
    
@router.post("/internship",response_model=InternshipResponse
)
def internship(payload: Email):
    analysis = analyze_internship_email(
        payload.email
    )
    return InternshipResponse(
        analysis=analysis
    )

@router.post("/job",response_model=JobResponse
)
def job(payload: Email):
    analysis = analyze_job_email(
        payload.email
    )
    return JobResponse(
        analysis=analysis
    )