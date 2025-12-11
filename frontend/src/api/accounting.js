import axios from "axios";
import { useAuthStore } from "../stores/auth";

const accountingApi = axios.create({
  baseURL: "http://localhost:9001",
});

// Attach access token
accountingApi.interceptors.request.use((config) => {
  const auth = useAuthStore();
  if (auth.accessToken) {
    config.headers.Authorization = `Bearer ${auth.accessToken}`;
  }
  return config;
});

export default accountingApi;
