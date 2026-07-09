import { useState } from "react";
import api from "../services/api";

function InteractionForm() {
  const [form, setForm] = useState({
    hcp_name: "",
    interaction_type: "",
    topics: "",
    sentiment: "",
    follow_up: "",
  });

  const handleChange = (e) => {
    setForm({
      ...form,
      [e.target.name]: e.target.value,
    });
  };

  const saveInteraction = async () => {
    try {
      const res = await api.post("/chat", {
        user_input: "Log interaction",
        ...form,
      });

      alert(res.data.response);

      // Clear form after successful save
      setForm({
        hcp_name: "",
        interaction_type: "",
        topics: "",
        sentiment: "",
        follow_up: "",
      });

    } catch (error) {
      console.error(error);
      alert("Failed to save interaction");
    }
  };

  return (
    <div>
      <input
        type="text"
        name="hcp_name"
        value={form.hcp_name}
        placeholder="HCP Name"
        onChange={handleChange}
      />
      <br />
      <br />

      <input
        type="text"
        name="interaction_type"
        value={form.interaction_type}
        placeholder="Interaction Type"
        onChange={handleChange}
      />
      <br />
      <br />

      <textarea
        name="topics"
        value={form.topics}
        placeholder="Topics Discussed"
        rows="4"
        onChange={handleChange}
      />
      <br />
      <br />

      <input
        type="text"
        name="sentiment"
        value={form.sentiment}
        placeholder="Sentiment"
        onChange={handleChange}
      />
      <br />
      <br />

      <input
        type="text"
        name="follow_up"
        value={form.follow_up}
        placeholder="Follow Up"
        onChange={handleChange}
      />
      <br />
      <br />

      <button type="button" onClick={saveInteraction}>
        Save Interaction
      </button>
    </div>
  );
}

export default InteractionForm;