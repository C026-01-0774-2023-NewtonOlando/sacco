import React, { useEffect, useState } from "react";
import { getLoans } from "../services/api";

export default function Loans() {
  const [loans, setLoans] = useState([]);

  useEffect(() => {
    const fetchLoans = async () => {
      const data = await getLoans();
      setLoans(data);
    };
    fetchLoans();
  }, []);

  return (
    <div>
      <h2>Your Loans</h2>
      <ul>
        {loans.map((loan) => (
          <li key={loan.id}>
            Amount: {loan.amount} | Status: {loan.status}
          </li>
        ))}
      </ul>
    </div>
  );
}
