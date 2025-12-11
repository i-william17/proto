import { defineStore } from "pinia";
import axios from "axios";
import { useToastStore } from "./toast";

const IAM_URL = "http://localhost:8000";

export const useAuthStore = defineStore("auth", {
  state: () => ({
    accessToken: localStorage.getItem("access_token") || null,
    refreshToken: localStorage.getItem("refresh_token") || null,
    user: JSON.parse(localStorage.getItem("user") || "null"),

    _silentInterval: null,
  }),

  actions: {
    /* ---------------------------------------------------------
       LOGIN
    --------------------------------------------------------- */
    async login(email, password) {
      const toast = useToastStore(); // <-- toast store

      try {
        const res = await axios.post(`${IAM_URL}/auth/login`, {
          email,
          password,
        });

        this.accessToken = res.data.access_token;
        this.refreshToken = res.data.refresh_token;

        localStorage.setItem("access_token", this.accessToken);
        localStorage.setItem("refresh_token", this.refreshToken);

        // Load user + silent refresh
        await this.bootstrapUser();

        // SUCCESS TOAST
        toast.success("Login successful! Welcome back");

        return true;
      } catch (err) {
        toast.error("Invalid credentials. Please try again.");
        return false;
      }
    },

    /* ---------------------------------------------------------
       LOGOUT
    --------------------------------------------------------- */
    logout() {
      this.accessToken = null;
      this.refreshToken = null;
      this.user = null;

      localStorage.removeItem("access_token");
      localStorage.removeItem("refresh_token");
      localStorage.removeItem("user");

      if (this._silentInterval) {
        clearInterval(this._silentInterval);
        this._silentInterval = null;
      }
    },

    /* ---------------------------------------------------------
       REFRESH TOKEN
    --------------------------------------------------------- */
    async refresh() {
      if (!this.refreshToken) return false;

      try {
        const res = await axios.post(`${IAM_URL}/auth/refresh`, {
          refresh_token: this.refreshToken,
        });

        this.accessToken = res.data.access_token;
        this.refreshToken = res.data.refresh_token;

        localStorage.setItem("access_token", this.accessToken);
        localStorage.setItem("refresh_token", this.refreshToken);

        return true;
      } catch (err) {
        console.warn("Refresh failed:", err.response?.data || err);
        return false;
      }
    },

    /* ---------------------------------------------------------
       LOAD USER
    --------------------------------------------------------- */
    async loadUser() {
      if (!this.accessToken) return null;

      try {
        const res = await axios.get(`${IAM_URL}/auth/me`, {
          headers: { Authorization: `Bearer ${this.accessToken}` },
        });

        this.user = res.data;
        localStorage.setItem("user", JSON.stringify(res.data));

        return res.data;
      } catch {
        return null;
      }
    },

    /* ---------------------------------------------------------
       SILENT BACKGROUND REFRESH
    --------------------------------------------------------- */
    startSilentRefresh() {
      if (this._silentInterval) clearInterval(this._silentInterval);

      this._silentInterval = setInterval(async () => {
        console.log("⏳ Silent refresh triggered…");

        const ok = await this.refresh();
        if (!ok) {
          console.warn("Silent refresh failed → logout");
          this.logout();
          window.location.href = "/login";
        }
      }, 10 * 60 * 1000);
    },

    /* ---------------------------------------------------------
       APP BOOTSTRAP
    --------------------------------------------------------- */
    async bootstrapUser() {
      // 1️⃣ Try loading user
      const user = await this.loadUser();
      if (user) {
        this.startSilentRefresh();
        return true;
      }

      // 2️⃣ Try refresh token
      const refreshed = await this.refresh();
      if (!refreshed) return false;

      // 3️⃣ Try loading user again
      const userAgain = await this.loadUser();
      if (userAgain) {
        this.startSilentRefresh();
        return true;
      }

      return false;
    },
  },
});
