import axios from "axios";

const API_BASE = "http://127.0.0.1:8000"; // Your FastAPI server

export async function analyzeMessage(text) {
  try {
    const response = await axios.post(`${API_BASE}/analyze`, { text });
    return response.data;
  } catch (err) {
    console.error("API ERROR:", err);
    return { error: "Backend not reachable" };
  }
}
