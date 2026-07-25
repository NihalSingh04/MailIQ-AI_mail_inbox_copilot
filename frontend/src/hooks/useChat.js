import { useState } from "react";

import { sendMessage } from "../services/chatService";

export function useChat() {

    const [messages, setMessages] = useState([]);

    const [loading, setLoading] = useState(false);

    const [conversationId] = useState(
        crypto.randomUUID()
    );

    async function send(query) {

        const userMessage = {

            role: "user",

            content: query,

        };

        setMessages((prev) => [

            ...prev,

            userMessage,

        ]);

        setLoading(true);

        try {

            const response = await sendMessage(
                query,
                conversationId
            );

            const assistantMessage = {

                role: "assistant",

                content: response.answer,

                sources: response.sources,

            };

            setMessages((prev) => [

                ...prev,

                assistantMessage,

            ]);

        }

        finally {

            setLoading(false);

        }

    }

    return {

        messages,

        loading,

        send,

    };

}