import axios from "axios";

export const IAM_URL = "http://localhost:8000";
export const ACCOUNTING_URL = "http://localhost:8001";

export const iamClient = axios.create({
  baseURL: IAM_URL,
});

export const accountingClient = axios.create({
  baseURL: ACCOUNTING_URL,
});

// Attach token manually in the component for clarity.
