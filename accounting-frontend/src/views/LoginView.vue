<template>
  <LayoutShell>
    <div class="max-w-md mx-auto bg-white rounded-2xl shadow p-6 space-y-4">
      <h2 class="text-lg font-semibold text-slate-800">Login via IAM</h2>
      <p class="text-sm text-slate-500">
        Authenticate using IAM's <code>/auth/login</code> endpoint.
      </p>

      <div class="space-y-3">
        <div>
          <label class="block text-sm font-medium text-slate-700">Email</label>
          <input
            v-model="email"
            type="email"
            class="mt-1 block w-full border rounded-md px-3 py-2 text-sm"
            placeholder="you@example.com"
          />
        </div>

        <div>
          <label class="block text-sm font-medium text-slate-700">Password</label>
          <input
            v-model="password"
            type="password"
            class="mt-1 block w-full border rounded-md px-3 py-2 text-sm"
            placeholder="••••••••"
          />
        </div>

        <button
          @click="handleLogin"
          :disabled="auth.loading || !email || !password"
          class="w-full mt-2 px-4 py-2 rounded-md text-sm font-medium
                 text-white bg-indigo-600 hover:bg-indigo-700
                 disabled:opacity-50 disabled:cursor-not-allowed"
        >
          {{ auth.loading ? "Logging in..." : "Login" }}
        </button>
      </div>

      <!-- Token Preview Section -->
      <div v-if="auth.accessToken" class="mt-4 space-y-1">
        <p class="text-xs text-slate-500 font-medium">
          Current access token (truncated):
        </p>

        <div
          class="text-[10px] break-all bg-slate-50 border rounded p-2 cursor-pointer"
          @click="showFullToken = !showFullToken"
        >
          <template v-if="showFullToken">
            {{ auth.accessToken }}
          </template>
          <template v-else>
            {{ auth.accessToken.slice(0, 80) }}...
          </template>
        </div>

        <button
          class="text-xs text-indigo-600 hover:underline"
          @click="showFullToken = !showFullToken"
        >
          {{ showFullToken ? "Hide full token" : "Show full token" }}
        </button>
      </div>
    </div>
  </LayoutShell>
</template>

<script setup>
import { ref } from "vue";
import { useRouter } from "vue-router";
import { useAuthStore } from "../stores/auth";
import LayoutShell from "../components/LayoutShell.vue";

const email = ref("");             // <-- Your production login starts empty
const password = ref("");
const showFullToken = ref(false);  // token reveal toggle

const auth = useAuthStore();
const router = useRouter();

// ----------------------------------------------
// LOGIN HANDLER
// ----------------------------------------------
const handleLogin = async () => {
  if (!email.value || !password.value) return;

  const ok = await auth.login(email.value, password.value);
  if (ok) {
    router.push({ name: "invoices" });
  }
};
</script>
