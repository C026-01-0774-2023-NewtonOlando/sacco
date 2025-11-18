// src/pages/Dashboard.jsx
import React from "react";

function Dashboard() {
  return (
    <div style={styles.container}>
      <h2 style={styles.title}>Dashboard</h2>

      <div style={styles.card}>
        <h3 style={styles.amountTitle}>Pay to:</h3>
        <p style={styles.number}>0792592184</p>
      </div>
    </div>
  );
}

const styles = {
  container: {
    textAlign: "center",
    paddingTop: "40px",
  },
  title: {
    fontSize: "28px",
    marginBottom: "20px",
  },
  card: {
    width: "300px",
    margin: "auto",
    padding: "20px",
    border: "1px solid #ddd",
    borderRadius: "8px",
    background: "white",
    boxShadow: "0 0 10px rgba(0,0,0,0.1)",
  },
  amountTitle: {
    fontSize: "20px",
    marginBottom: "10px",
  },
  number: {
    fontSize: "22px",
    fontWeight: "bold",
    color: "#007bff",
  },
};

export default Dashboard;
