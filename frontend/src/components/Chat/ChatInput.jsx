import { useState } from "react";

function ChatInput(){

    const [query,setQuery]=useState("");

    return(

        <div className="chat-input">

            <input

                value={query}

                onChange={(e)=>setQuery(e.target.value)}

                placeholder="Ask MailIQ anything..."

            />

            <button>

                Send

            </button>

        </div>

    );

}

export default ChatInput;