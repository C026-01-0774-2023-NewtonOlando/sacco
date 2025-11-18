import React from "react";
import { Link } from "react-router-dom";

function Home() {
  const buttonStyle = {
    backgroundColor: "#007bff",
    color: "#fff",
    padding: "12px 25px",
    borderRadius: "8px",
    textDecoration: "none",
    fontWeight: "bold",
    display: "inline-block",
    margin: "10px",
    transition: "background 0.3s",
  };

  const containerStyle = {
    textAlign: "center",
    marginTop: "100px",
  };

  return (
    <div style={containerStyle}>
      <h1 style={{ color: "#333" }}>Welcome to SACCO Management System</h1>
      <p>Manage your loans, payments, and member information easily.</p>
      <div>
        <Link to="/register" style={buttonStyle}>Register</Link>
        <Link to="/login" style={buttonStyle}>Login</Link>
        <Link to="/payment" style={buttonStyle}>Make Payment</Link>
        <Link to="/admin" style={buttonStyle}>Admin Dashboard</Link>
      </div>
    </div>
  );
}

export default Home;
