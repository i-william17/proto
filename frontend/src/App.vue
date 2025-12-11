<template>
  <div class="min-h-screen bg-gradient-to-br from-gray-50 to-gray-100 text-gray-800 relative">

    <!-- Soft background pattern -->
    <div class="absolute inset-0 opacity-[0.15] pointer-events-none 
                bg-[url('https://www.toptal.com/designers/subtlepatterns/uploads/dot-grid.png')]"></div>

    <!-- Navbar -->
    <header class="backdrop-blur-xl bg-white/70 border-b border-gray-200 shadow-sm sticky top-0 z-40">
      <nav class="mx-auto px-6 py-4 flex justify-between items-center max-w-7xl">
        
        <!-- Logo -->
        <h1
          class="text-2xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent cursor-pointer"
          @click="goHome"
        >
          Demo
        </h1>

        <!-- User Info -->
        <div v-if="auth.accessToken" class="flex items-center gap-4">
          <span class="text-sm text-gray-600">
            {{ auth.user?.email }}
          </span>

          <button
            class="px-4 py-2 rounded-lg text-white font-medium
                   bg-gradient-to-r from-red-500 to-red-600 shadow 
                   hover:shadow-lg hover:scale-105 active:scale-95
                   transition duration-200"
            @click="logout"
          >
            Logout
          </button>
        </div>
      </nav>
    </header>

    <!-- Page -->
    <main class="max-w-7xl mx-auto px-6 py-10 relative">
      <RouterView />
    </main>

  </div>
</template>

<script setup>
import { onMounted } from "vue";
import { useRouter } from "vue-router";
import { useAuthStore } from "./stores/auth";
import { useToastStore } from "./stores/toast";

const auth = useAuthStore();
const toast = useToastStore();
const router = useRouter();

/* -----------------------------------------------------------
   AUTH BOOTSTRAP LOGIC
----------------------------------------------------------- */
onMounted(async () => {
  if (!auth.accessToken) {
    router.push("/login");
    toast.info("Please log in to continue.");
    return;
  }

  const success = await auth.bootstrapUser();

  if (!success) {
    toast.error("Session expired. Please log in again.");
    auth.logout();
    router.push("/login");
  }
});

const logout = () => {
  auth.logout();
  toast.success("Logged out successfully.");
  router.push("/login");
};

const goHome = () => router.push("/invoices");
</script>

<style>
@keyframes slideUp {
  0% { opacity: 0; transform: translateY(20px) scale(0.95); }
  100% { opacity: 1; transform: translateY(0) scale(1); }
}
.animate-slide-up {
  animation: slideUp 0.35s ease-out forwards;
}

.toast-fade-enter-active,
.toast-fade-leave-active {
  transition: all 0.3s ease;
}
.toast-fade-enter-from,
.toast-fade-leave-to {
  opacity: 0;
  transform: translateY(10px);
}
</style>
