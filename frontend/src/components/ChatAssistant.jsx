import { useState } from "react";
import api from "../services/api";

function ChatAssistant() {
  const [message, setMessage] = useState("");
  const [reply, setReply] = useState("");

  const sendMessage = async () => {
    try {
      const res = await api.post("/chat", {
        user_input: message,
        hcp_name: "",
        interaction_type: "",
        topics: message,
        sentiment: "",
        follow_up: ""
      });

      setReply(res.data.response);
      setMessage("");
    } catch (error) {
      console.log(error);
      alert("Error connecting to backend");
    }
  };

  return (
    <div>
      <textarea
        rows="8"
        style={{ width: "100%" }}
        placeholder="Type your interaction with the HCP..."
        value={message}
        onChange={(e) => setMessage(e.target.value)}
      />

      <br />
      <br />

      <button onClick={sendMessage}>
        Ask AI
      </button>

      <br />
      <br />

      <h3>AI Response</h3>

      <div
        style={{
          border: "1px solid #ccc",
          padding: "15px",
          borderRadius: "8px",
          minHeight: "100px",
          background: "#f9f9f9",
        }}
      >
        {reply}
      </div>
    </div>
  );
}

export default ChatAssistant;