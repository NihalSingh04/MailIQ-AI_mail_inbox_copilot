import api from "./api";

export async function sendMessage(
    query,
    conversationId
) {

    const response = await api.post(
        "/chat",
        {
            query,
            conversation_id: conversationId,
        }
    );

    return response.data;

}