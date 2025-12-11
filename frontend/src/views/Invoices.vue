<template>
  <div class="p-6">
    <h1 class="text-2xl font-bold mb-4">Invoices</h1>
    <button
      @click="loadInvoices"
      class="mb-4 bg-green-600 text-white px-4 py-2 rounded hover:bg-green-700"
    >
      Load Invoices
    </button>

    <ul>
      <li v-for="inv in invoices" :key="inv.id">
        #{{ inv.id }} - {{ inv.amount }} (user: {{ inv.user_id }})
      </li>
    </ul>
  </div>
</template>

<script setup>
import { ref } from "vue";
import accountingApi from "../api/accounting";
import { useAuthStore } from "../stores/auth";

const invoices = ref([]);
const auth = useAuthStore();

const loadInvoices = async () => {
  try {
    const res = await accountingApi.get("/invoices/");
    invoices.value = res.data;
  } catch (err) {
    if (err.response?.status === 401 && auth.refreshToken) {
      // try refresh then retry
      await auth.refresh();
      const res = await accountingApi.get("/invoices/");
      invoices.value = res.data;
    } else {
      console.error(err);
    }
  }
};
</script>
