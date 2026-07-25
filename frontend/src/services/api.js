import axios from "axios";

const api = axios.create({
  baseURL: "http://localhost:8000/api",
  withCredentials: true, // Sends the session cookie
});

export async function syncInbox() {
  const response = await api.post("/sync");
  return response.data;
}