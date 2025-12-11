import { defineStore } from "pinia";
import { iamClient } from "../api/http";
import { useToastStore } from "./toast";

export const useAuthStore = defineStore("auth", {
  state: () => ({
    accessToken: localStorage.getItem("access_token") || null,
    refreshToken: localStorage.getItem("refresh_token") || null,
    loading: false,
  }),

  getters: {
    isAuthenticated: (state) => !!state.accessToken,
  },

  actions: {
    // ============================================
    // LOGIN
    // ============================================
    async login(email, password) {
      const toast = useToastStore();
      this.loading = true;

      try {
        const res = await iamClient.post("/auth/login", {
          email,
          password,
        });

        this.accessToken = res.data.access_token;
        this.refreshToken = res.data.refresh_token;

        localStorage.setItem("access_token", this.accessToken);
        localStorage.setItem("refresh_token", this.refreshToken);

        toast.success("Logged in successfully.");
        return true;

      } catch (err) {
        const detail = err.response?.data?.detail || "Login failed.";
        toast.error(detail);
        return false;

      } finally {
        this.loading = false;
      }
    },

    // ============================================
    // LOGOUT
    // ============================================
    logout() {
      this.accessToken = null;
      this.refreshToken = null;

      localStorage.removeItem("access_token");
      localStorage.removeItem("refresh_token");
    },

    // ============================================
    // REFRESH TOKENS (IAM Only)
    // RETURNS NEW ACCESS TOKEN
    // ============================================
    async refreshTokens() {
      const toast = useToastStore();

      if (!this.refreshToken) {
        throw new Error("No refresh token available");
      }

      try {
        const res = await iamClient.post("/auth/refresh", {
          refresh_token: this.refreshToken,
        });

        this.accessToken = res.data.access_token;
        this.refreshToken = res.data.refresh_token;

        localStorage.setItem("access_token", this.accessToken);
        localStorage.setItem("refresh_token", this.refreshToken);

        console.log("🔄 Token refreshed");
        return this.accessToken;

      } catch (err) {
        console.error("Refresh error:", err);
        toast.error("Session expired. Please log in again.");

        this.logout();
        throw err;
      }
    },
  },
});
