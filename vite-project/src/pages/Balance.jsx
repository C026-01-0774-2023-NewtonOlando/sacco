import React, { useEffect, useState } from "react";

function Balance({ userEmail }) {
  const [balance, setBalance] = useState(null);
  const [msg, setMsg] = useState("");

  useEffect(() => {
    if (!userEmail) {
      setMsg("Please login to view balance.");
      return;
    }

    async function fetchBalance() {
      const res = await fetch(`http://127.0.0.1:8001/users/balance/${userEmail}`);
      const data = await res.json();

      if (res.ok) {
        setBalance(data.balance);
      } else {
        setMsg(data.detail);
      }
    }

    fetchBalance();
  }, [userEmail]);

  return (
    <div style={styles.container}>
      <h2>Balance</h2>

      {!userEmail ? (
        <p>{msg}</p>
      ) : (
        <div style={styles.card}>
          <h3>Your Balance:</h3>
          <p style={styles.amount}>{balance !== null ? balance : "Loading..."}</p>
        </div>
      )}
    </div>
  );
}

const styles = {
  container: { textAlign: "center" },
  card: {
    width: "300px",
    margin: "auto",
    padding: "20px",
    border: "1px solid #ddd",
    borderRadius: "8px",
  },
  amount: {
    fontSize: "25px",
    fontWeight: "bold",
    color: "#007bff",
  }
};

export default Balance;
