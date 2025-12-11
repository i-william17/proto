<template>
  <div class="min-h-screen bg-gradient-to-br from-slate-50 to-slate-100">
    <header
      class="bg-white/80 backdrop-blur border-b border-slate-200 sticky top-0 z-30"
    >
      <div class="max-w-5xl mx-auto px-4 py-3 flex items-center justify-between">
        <h1
          class="font-bold text-xl bg-gradient-to-r from-indigo-600 to-sky-500 bg-clip-text text-transparent"
        >
          Accounting Microservice Demo
        </h1>

        <div class="flex items-center gap-3">
          <span v-if="auth.isAuthenticated" class="text-sm text-slate-600">
            Authenticated
          </span>

          <button
            v-if="auth.isAuthenticated"
            @click="handleLogout"
            class="px-3 py-1.5 rounded-md text-sm bg-rose-500 text-white hover:bg-rose-600"
          >
            Logout
          </button>
        </div>
      </div>
    </header>

    <main class="max-w-5xl mx-auto px-4 py-6">
      <slot />
    </main>
  </div>
</template>

<script setup>
import { useAuthStore } from "../stores/auth";
import { useRouter } from "vue-router";

const auth = useAuthStore();
const router = useRouter();

const handleLogout = () => {
  auth.logout();
  router.push({ name: "login" });
};
</script>
