<template>
  <div class="fixed bottom-4 right-4 space-y-2 z-50">
    <transition-group name="toast" tag="div">
      <div
        v-for="item in toast.items"
        :key="item.id"
        class="px-4 py-2 rounded-lg shadow text-sm text-white flex items-center gap-2"
        :class="
          item.type === 'error'
            ? 'bg-rose-500'
            : 'bg-emerald-500'
        "
      >
        <span>{{ item.message }}</span>
      </div>
    </transition-group>
  </div>
</template>

<script setup>
import { useToastStore } from "../stores/toast";

const toast = useToastStore();
</script>

<style scoped>
.toast-enter-active,
.toast-leave-active {
  transition: all 0.2s ease;
}
.toast-enter-from,
.toast-leave-to {
  opacity: 0;
  transform: translateY(6px);
}
</style>
