<template>
  <LayoutShell>
    <div class="bg-white rounded-2xl shadow p-6 space-y-4">
      <div class="flex items-center justify-between">
        <div>
          <h2 class="text-lg font-semibold">Invoices</h2>
          <p class="text-sm text-slate-500">From Accounting Microservice</p>
        </div>

        <div class="flex items-center gap-3">

          <!-- REFRESH BUTTON -->
          <button
            @click="loadInvoices"
            :disabled="loading"
            class="px-3 py-1.5 rounded-md text-sm font-medium text-white bg-emerald-600 hover:bg-emerald-700 disabled:opacity-50"
          >
            {{ loading ? "Loading..." : "Refresh" }}
          </button>

          <!-- LOGOUT BUTTON -->
          <button
            @click="logoutUser"
            class="px-3 py-1.5 rounded-md text-sm font-medium bg-red-600 text-white hover:bg-red-700"
          >
            Logout
          </button>
        </div>
      </div>

      <p v-if="error" class="text-red-600 text-sm">{{ error }}</p>

      <table v-if="invoices.length" class="w-full text-sm border-t">
        <thead>
          <tr class="border-b bg-slate-50">
            <th class="py-2 px-2">ID</th>
            <th class="py-2 px-2">Amount</th>
            <th class="py-2 px-2">Currency</th>
            <th class="py-2 px-2">User</th>
          </tr>
        </thead>
        <tbody>
          <tr
            v-for="inv in invoices"
            :key="inv.id"
            class="border-b last:border-b-0"
          >
            <td class="py-2 px-2">{{ inv.id }}</td>
            <td class="py-2 px-2">{{ inv.amount }}</td>
            <td class="py-2 px-2">{{ inv.currency }}</td>
            <td class="py-2 px-2">{{ inv.user_id }}</td>
          </tr>
        </tbody>
      </table>

      <p v-else-if="!loading" class="text-slate-500 text-sm">
        No invoices found.
      </p>
    </div>
  </LayoutShell>
</template>

<script setup>
import { ref, onMounted } from "vue";
import { useRouter } from "vue-router";
import { accountingClient } from "../api/http";
import { useAuthStore } from "../stores/auth";

const invoices = ref([]);
const loading = ref(false);
const error = ref("");

const auth = useAuthStore();
const router = useRouter();

const loadInvoices = async () => {
  loading.value = true;
  error.value = "";

  try {
    const res = await accountingClient.get("/invoices/");
    invoices.value = res.data;
  } catch (err) {
    error.value =
      err.response?.data?.detail || "Failed to load invoices.";
  }

  loading.value = false;
};

const logoutUser = () => {
  auth.logout();
  router.push({ name: "login" });
};

onMounted(loadInvoices);
</script>
