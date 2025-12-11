import axios from "axios";
import { useAuthStore } from "../stores/auth";
import { useToastStore } from "../stores/toast";

const api = axios.create({
  baseURL: "http://localhost:8000",
});

// ---------------------------------------------------------
// REQUEST INTERCEPTOR — ATTACH ACCESS TOKEN
// ---------------------------------------------------------
api.interceptors.request.use((config) => {
  const auth = useAuthStore();

  if (auth.accessToken) {
    config.headers.Authorization = `Bearer ${auth.accessToken}`;
  }

  return config;
});

// ---------------------------------------------------------
// RESPONSE INTERCEPTOR — AUTO REFRESH TOKEN ON 401
// ---------------------------------------------------------
api.interceptors.response.use(
  (response) => response,
  async (error) => {
    const auth = useAuthStore();
    const toast = useToastStore();

    const originalRequest = error.config;

    // Do not try refresh for login/refresh endpoints
    if (originalRequest.url.includes("/auth")) {
      return Promise.reject(error);
    }

    if (error.response?.status === 401 && !originalRequest._retry) {
      originalRequest._retry = true;

      const refreshed = await auth.refresh();

      if (!refreshed) {
        toast.error("Session expired. Please login again.");
        auth.logout();
        window.location.href = "/login";
        return Promise.reject(error);
      }

      // Retry original request
      originalRequest.headers["Authorization"] = `Bearer ${auth.accessToken}`;
      return api(originalRequest);
    }

    return Promise.reject(error);
  }
);

export default api;
