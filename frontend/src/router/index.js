import { createRouter, createWebHistory } from "vue-router";
import { useAuthStore } from "../stores/auth";
import { useToastStore } from "../stores/toast";

import Login from "../views/Login.vue";
import Invoices from "../views/Invoices.vue";
import Dashboard from "../views/OverviewTab.vue";

const routes = [
  { path: "/login", name: "login", component: Login, meta: { guest: true } },
  { path: "/invoices", name: "invoices", component: Invoices, meta: { requiresAuth: true } },
  { path: "/", name: "dashboard", component: Dashboard, meta: { requiresAuth: true } },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

// ---------------------------------------------------------
// PROTECTED ROUTES
// ---------------------------------------------------------
router.beforeEach(async (to) => {
  const auth = useAuthStore();
  const toast = useToastStore();

  // Guest-only pages (login)
  if (to.meta.guest && auth.accessToken) {
    return "/";
  }

  // Protected routes
  if (to.meta.requiresAuth) {
    if (!auth.accessToken) return "/login";

    // Validate token with /me
    const ok = await auth.bootstrapUser();
    if (!ok) {
      toast.error("Session expired. Please login again.");
      auth.logout();
      return "/login";
    }
  }
});

export default router;
