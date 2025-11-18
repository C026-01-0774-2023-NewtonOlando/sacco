import React, { useState } from "react";

function AdminDashboard() {
  const [email, setEmail] = useState("");
  const [balance, setBalance] = useState("");
  const [msg, setMsg] = useState("");

  const updateBalance = async () => {
    const res = await fetch("http://127.0.0.1:8001/admin/update-balance", {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ email, balance: Number(balance) })
    });

    const data = await res.json();
    setMsg(data.detail || "Updated!");
  };

  return (
    <div>
      <h2>Admin Dashboard</h2>

      <div style={styles.card}>
        <input
          type="email"
          placeholder="User Email"
          value={email}
          onChange={(e) => setEmail(e.target.value)}
          style={styles.input}
        />

        <input
          type="number"
          placeholder="New Balance"
          value={balance}
          onChange={(e) => setBalance(e.target.value)}
          style={styles.input}
        />

        <button onClick={updateBalance} style={styles.button}>Update Balance</button>
      </div>

      <p>{msg}</p>
    </div>
  );
}

const styles = {
  card: {
    width: "300px",
    margin: "auto",
    display: "flex",
    flexDirection: "column",
    gap: "10px",
  },
  input: {
    padding: "10px",
    fontSize: "16px",
  },
  button: {
    padding: "10px",
    background: "#007bff",
    color: "white",
    border: "none",
    fontSize: "17px",
    cursor: "pointer",
  }
};

export default AdminDashboard;
