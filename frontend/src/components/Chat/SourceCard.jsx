function SourceCard({

    subject,

    sender,

    date

}){

    return(

        <div className="source-card">

            <h4>

                {subject}

            </h4>

            <p>

                {sender}

            </p>

            <small>

                {date}

            </small>

        </div>

    );

}

export default SourceCard;