import MessageBubble from "./MessageBubble";
import SourceCard from "./SourceCard";

function ChatWindow(){

    return(

        <div className="messages">

            <MessageBubble

                role="assistant"

                message="Welcome to MailIQ."

            />

            <SourceCard

                subject="Summer Internship"

                sender="Google"

                date="24 Jul"

            />

        </div>

    );

}

export default ChatWindow;