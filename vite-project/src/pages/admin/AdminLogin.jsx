import React, { useState } from "react";

function AdminLogin() {
  const [password, setPassword] = useState("");
  const [msg, setMsg] = useState("");

  const handleAdminLogin = (e) => {
    e.preventDefault();

    if (password === "admin123") {
      window.location.href = "/admin/dashboard";
    } else {
      setMsg("Wrong admin password");
    }
  };

  return (
    <div>
      <h2>Admin Login</h2>

      <form onSubmit={handleAdminLogin} style={styles.form}>
        <input
          type="password"
          placeholder="Enter Admin Password"
          value={password}
          onChange={(e) => setPassword(e.target.value)}
          style={styles.input}
        />

        <button type="submit" style={styles.button}>Login</button>
      </form>

      <p>{msg}</p>
    </div>
  );
}

const styles = {
  form: {
    display: "flex",
    flexDirection: "column",
    gap: "10px",
    width: "250px",
    margin: "auto",
  },
  input: {
    padding: "10px",
    fontSize: "16px",
  },
  button: {
    padding: "10px",
    background: "black",
    color: "white",
    border: "none",
    fontSize: "17px",
    cursor: "pointer",
  }
};

export default AdminLogin;
