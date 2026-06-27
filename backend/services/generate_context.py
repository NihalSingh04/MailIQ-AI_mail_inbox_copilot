def generate_email_context(emails:list):
    context = ""

    for idx, email in enumerate(emails, start=1):

        context += f"""
        EMAIL {idx}

        Sender:
        {email["sender"]}

        Subject:
        {email["subject"]}

        Body:
        {email["body"]}

        -----------------------
        """

    return context