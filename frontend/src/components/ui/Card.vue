<script setup lang="ts">
interface Props {
  padding?: 'sm' | 'md' | 'lg' | 'none';
}

const props = withDefaults(defineProps<Props>(), {
  padding: 'md',
});

const paddingClass = {
  none: '',
  sm: 'p-3',
  md: 'p-4',
  lg: 'p-6',
}[props.padding];
</script>

<template>
  <div class="bg-white border border-gray-200 rounded-xl shadow-sm">
    <div :class="paddingClass">
      <slot />
    </div>
  </div>
</template>
