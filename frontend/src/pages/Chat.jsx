import Navbar from "../components/Navbar/Navbar";
import Sidebar from "../components/Sidebar/Sidebar";

import ChatWindow from "../components/Chat/ChatWindow";
import ChatInput from "../components/Chat/ChatInput";

import "./Chat.css";

function Chat() {

    return (

        <div className="chat-page">

            <Sidebar />

            <div className="chat-main">

                <Navbar />

                <div className="chat-container">

                    <div className="chat-body">

                        <ChatWindow/>

                    </div>

                    <div className="chat-footer">

                        <ChatInput/>

                    </div>

                </div>

            </div>

        </div>

    );

}

export default Chat;