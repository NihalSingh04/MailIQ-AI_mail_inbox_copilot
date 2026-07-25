def generate_email_context(chunks: list):

    context = ""

    for idx, chunk in enumerate(chunks, start=1):

        metadata = chunk["metadata"]

        context += f"""
        CHUNK {idx}

        Sender:
        {metadata["sender"]}

        Subject:
        {metadata["subject"]}

        Date:
        {metadata["date"]}

        Content:
        {chunk["text"]}

        -----------------------
        """

        print("<><><>generate email context executed<><><>")

    return context