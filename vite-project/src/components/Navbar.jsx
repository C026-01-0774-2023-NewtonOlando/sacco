import React from "react";
import { Link } from "react-router-dom";

function Navbar({ userEmail }) {
  return (
    <nav style={styles.nav}>
      <Link to="/" style={styles.link}>Dashboard</Link>
      <Link to="/register" style={styles.link}>Register</Link>
      <Link to="/login" style={styles.link}>Login</Link>

      {/* Only show Balance when logged in */}
      {userEmail && <Link to="/balance" style={styles.link}>Balance</Link>}
    </nav>
  );
}

const styles = {
  nav: {
    display: "flex",
    justifyContent: "center",
    gap: "20px",
    padding: "15px",
    backgroundColor: "#007bff",
  },
  link: {
    color: "white",
    textDecoration: "none",
    fontWeight: "bold",
  },
};

export default Navbar;
