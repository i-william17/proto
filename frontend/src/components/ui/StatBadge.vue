<script setup lang="ts">
defineProps<{
  status: 'up' | 'down' | 'warning' | 'neutral';
  text: string;
}>();

const classes = {
  up: 'bg-emerald-50 text-emerald-700',
  down: 'bg-rose-50 text-rose-700',
  warning: 'bg-amber-50 text-amber-700',
  neutral: 'bg-gray-100 text-gray-700',
};
</script>

<template>
  <span
    class="inline-flex px-2 py-0.5 text-[11px] rounded-full font-medium"
    :class="classes[status]"
  >
    {{ text }}
  </span>
</template>
