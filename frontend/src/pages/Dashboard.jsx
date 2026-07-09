import InteractionForm from "../components/InteractionForm";
import ChatAssistant from "../components/ChatAssistant";

function Dashboard() {
  return (
    <div
      style={{
        display: "flex",
        gap: "20px",
        padding: "20px",
        fontFamily: "Inter, sans-serif",
        background: "#f4f6f9",
        minHeight: "100vh",
      }}
    >
      <div
        style={{
          flex: 1,
          background: "#fff",
          padding: "20px",
          borderRadius: "10px",
          boxShadow: "0 2px 8px rgba(0,0,0,0.1)",
        }}
      >
        <h2>Log HCP Interaction</h2>
        <InteractionForm />
      </div>

      <div
        style={{
          flex: 1,
          background: "#fff",
          padding: "20px",
          borderRadius: "10px",
          boxShadow: "0 2px 8px rgba(0,0,0,0.1)",
        }}
      >
        <h2>AI Assistant</h2>
        <ChatAssistant />
      </div>
    </div>
  );
}

export default Dashboard;