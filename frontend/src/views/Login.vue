<template>
  <div class="flex h-screen items-center justify-center bg-gray-100">
    <form @submit.prevent="handleLogin" class="bg-white p-8 rounded shadow w-80">
      <h2 class="text-xl font-bold mb-4">Login (IAM)</h2>
      <input v-model="email" type="email" placeholder="Email" class="input" />
      <input v-model="password" type="password" placeholder="Password" class="input mt-3" />
      <button class="mt-4 w-full bg-blue-600 text-white py-2 rounded hover:bg-blue-700">
        Login
      </button>
    </form>
  </div>
</template>

<script setup>
import { ref } from "vue";
import { useRouter } from "vue-router";
import { useAuthStore } from "../stores/auth";

const email = ref("");
const password = ref("");
const auth = useAuthStore();
const router = useRouter();

const handleLogin = async () => {
  await auth.login(email.value, password.value);
  router.push("/invoices");
};
</script>

<style>
.input {
  @apply border rounded w-full p-2;
}
</style>
