const BACKEND_URL = "http://localhost:8000/api";

export function connectGmail() {
    window.location.href = `${BACKEND_URL}/auth/login`;
}