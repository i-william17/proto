import axios from "axios";
import { useAuthStore } from "../stores/auth";
import { useToastStore } from "../stores/toast";

// ===========================================
// BASE URLS
// ===========================================
export const IAM_URL = "http://localhost:8000";
export const ACCOUNTING_URL = "http://localhost:8001";

// Root clients
export const iamClient = axios.create({
  baseURL: IAM_URL,
});

export const accountingClient = axios.create({
  baseURL: ACCOUNTING_URL,
});

// ===========================================
// REQUEST INTERCEPTOR – attach access token
// ===========================================
accountingClient.interceptors.request.use((config) => {
  const auth = useAuthStore();

  if (auth.accessToken) {
    config.headers.Authorization = `Bearer ${auth.accessToken}`;
  }

  return config;
});

// ===========================================
// RESPONSE INTERCEPTOR – 401 = LOGOUT
// ===========================================
accountingClient.interceptors.response.use(
  (response) => response,
  async (error) => {
    const auth = useAuthStore();
    const toast = useToastStore();

    if (error.response && error.response.status === 401) {
      toast.error("Session expired. Please log in again.");
      auth.logout();
      window.location.href = "/login";
    }

    return Promise.reject(error);
  }
);


// ===========================================
// RESPONSE INTERCEPTOR – 401 auto-refresh
// ===========================================
// let isRefreshing = false;
// let queue = [];

// // Helper: process queued requests after refresh succeeds
// function processQueue(error, token = null) {
//   queue.forEach((promise) => {
//     if (error) promise.reject(error);
//     else promise.resolve(token);
//   });
//   queue = [];
// }

// accountingClient.interceptors.response.use(
//   (response) => response,
//   async (error) => {
//     const auth = useAuthStore();
//     const toast = useToastStore();
//     const original = error.config;

//     // Only handle 401 from accounting microservice
//     if (
//       error.response &&
//       error.response.status === 401 &&
//       !original._retry &&
//       auth.refreshToken
//     ) {
//       original._retry = true;

//       // --- If already refreshing, queue request ---
//       if (isRefreshing) {
//         return new Promise((resolve, reject) => {
//           queue.push({
//             resolve: (token) => {
//               original.headers["Authorization"] = `Bearer ${token}`;
//               resolve(accountingClient(original));
//             },
//             reject,
//           });
//         });
//       }

//       // --- Start refresh ---
//       isRefreshing = true;

//       try {
//         const newToken = await auth.refreshTokens(); // MUST RETURN access token

//         processQueue(null, newToken);
//         isRefreshing = false;

//         // Retry original request with new token
//         original.headers["Authorization"] = `Bearer ${newToken}`;
//         return accountingClient(original);
//       } catch (refreshErr) {
//         processQueue(refreshErr, null);
//         isRefreshing = false;

//         toast.error("Session expired. Please log in again.");
//         auth.logout();
//         window.location.href = "/login";
//         return Promise.reject(refreshErr);
//       }
//     }

//     // Normal error (not 401 or no refresh token)
//     return Promise.reject(error);
//   }
// );
