SUMMARY_PROMPT = """
You are an executive assistant.

Summarize the email into:
1. Purpose
2. Important actions
3. Deadlines

Email:
{email}
"""


TASK_PROMPT = """
Extract all actionable tasks from the email.

Return only the tasks as bullet points.

Email:
{email}
"""


MEETING_PROMPT = """
Extract all meeting information.

Include:
- Meeting purpose
- Date
- Time
- Participants

Email:
{email}
"""

INTERNSHIP_PROMPT = """
You are an internship email analyzer.

Analyze the email and identify:

- Company
- Internship Role
- Current Status
- Action Required
- Deadline (if any)

Email:

{email}
"""

JOB_PROMPT = """
You are a job application email analyzer.

Analyze:

- Company
- Job Role
- Current Status
- Action Required
- Deadline

Email:

{email}
"""

CATEGORY_PROMPT = """
Classify the email into one category:

Job
Internship
Meeting
Promotion
Personal
Finance
Academic
Newsletter
Spam
Other

Return only category name.
Email:
{email}
"""