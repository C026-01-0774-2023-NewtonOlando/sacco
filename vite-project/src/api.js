// src/api.js
import axios from "axios";

const BASE = "http://127.0.0.1:8001";

const api = axios.create({
  baseURL: BASE,
  timeout: 5000,
});

export default api;
