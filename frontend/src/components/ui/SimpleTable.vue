<script setup lang="ts">
defineProps<{
  columns: string[];
  rows: Array<Record<string, any>>;
}>();
</script>

<template>
  <div class="overflow-x-auto">
    <table class="min-w-full text-sm">
      <thead>
        <tr class="text-left text-xs text-gray-500 border-b">
          <th v-for="col in columns" :key="col" class="py-2 pr-4">
            {{ col }}
          </th>
        </tr>
      </thead>

      <tbody class="divide-y divide-gray-100">
        <tr v-for="(row, i) in rows" :key="i">
          <td
            v-for="(col, index) in columns"
            :key="index"
            class="py-2 pr-4"
          >
            <span class="text-gray-700">
              {{ row[col] }}
            </span>
          </td>
        </tr>
      </tbody>
    </table>
  </div>
</template>
