import api from "./api";

export async function syncInbox() {

    const response = await api.post("/sync");

    return response.data;

}