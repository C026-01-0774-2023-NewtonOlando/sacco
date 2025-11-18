import React, { useState } from "react";
import axios from "axios";

export default function PaymentForm() {
  const [amount, setAmount] = useState("");
  const [phone, setPhone] = useState("");
  const [message, setMessage] = useState("");

  const handlePayment = async (e) => {
    e.preventDefault();
    setMessage("Processing payment...");

    try {
      const response = await axios.post("http://127.0.0.1:8000/api/pay", {
        phone,
        amount,
      });
      setMessage(response.data.message || "Payment successful!");
    } catch (err) {
      setMessage("Payment failed. Check backend connection.");
    }
  };

  return (
    <div>
      <h3>Make a Payment</h3>
      <form onSubmit={handlePayment}>
        <input
          type="text"
          placeholder="Phone Number"
          value={phone}
          onChange={(e) => setPhone(e.target.value)}
        />
        <br />
        <input
          type="number"
          placeholder="Amount"
          value={amount}
          onChange={(e) => setAmount(e.target.value)}
        />
        <br />
        <button type="submit">Pay</button>
      </form>
      <p>{message}</p>
    </div>
  );
}
