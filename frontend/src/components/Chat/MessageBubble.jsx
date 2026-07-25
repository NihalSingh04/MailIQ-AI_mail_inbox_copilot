function MessageBubble({

    role,

    message

}){

    return(

        <div className={`message ${role}`}>

            {message}

        </div>

    );

}

export default MessageBubble;