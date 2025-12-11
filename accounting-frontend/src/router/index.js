import { createRouter, createWebHistory } from "vue-router";
import LoginView from "../views/LoginView.vue";
import InvoicesView from "../views/InvoicesView.vue";
import { useAuthStore } from "../stores/auth";

const routes = [
  {
    path: "/login",
    name: "login",
    component: LoginView
  },
  {
    path: "/invoices",
    name: "invoices",
    component: InvoicesView,
    meta: { requiresAuth: true }
  },
  {
    path: "/:pathMatch(.*)*",
    redirect: "/invoices"
  }
];

const router = createRouter({
  history: createWebHistory(),
  routes
});

// Simple auth guard
router.beforeEach((to, from, next) => {
  const auth = useAuthStore();

  if (to.meta.requiresAuth && !auth.isAuthenticated) {
    return next({ name: "login" });
  }

  if (to.name === "login" && auth.isAuthenticated) {
    return next({ name: "invoices" });
  }

  return next();
});

export default router;
