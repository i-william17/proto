<script setup lang="ts">
type TabType =
  | 'overview'
  | 'escrow'
  | 'block-hours'
  | 'reward-ladder'
  | 'payouts'
  | 'multi-sponsor'
  | 'vat'
  | 'ar-ap'
  | 'approvals'
  | 'settings';

interface Props {
  activeTab: TabType;
}

const props = defineProps<Props>();

const tabTitles: Record<TabType, string> = {
  overview:      'Overview',
  escrow:        'Escrow & Invoices',
  'block-hours': 'Block Hour Payouts',
  'reward-ladder': 'Reward Ladder',
  payouts:       'Payouts & Transactions',
  'multi-sponsor': 'Multi-Sponsor Actions',
  vat:           'VAT & Compliance',
  'ar-ap':       'AR / AP Aging',
  approvals:     'Approvals',
  settings:      'Settings',
};
</script>

<template>
  <header class="h-16 px-6 border-b border-gray-200 bg-white flex items-center justify-between">
    <!-- Left: breadcrumb + title -->
    <div class="flex flex-col">
      <h1 class="text-lg font-semibold tracking-tight text-gray-900">
        {{ tabTitles[props.activeTab] }}
      </h1>
    </div>

    <!-- Right: actions + user -->
    <div class="flex items-center gap-4">
      <!-- Notifications -->
      <button
        type="button"
        class="relative inline-flex items-center justify-center w-9 h-9 rounded-full border border-gray-200 bg-gray-50 hover:bg-gray-100"
      >
        <span class="text-xs">🔔</span>
        <span
          class="absolute -top-0.5 -right-0.5 w-3 h-3 rounded-full bg-red-500 border border-white"
        />
      </button>

      <!-- User info -->
      <div class="flex items-center gap-3 pl-3 border-l border-gray-200">
        <div class="text-right">
          <div class="text-sm text-gray-900">Sarah Wanjiku</div>
          <div class="text-xs text-gray-500">Senior Accountant</div>
        </div>
        <div
          class="w-9 h-9 rounded-full bg-gradient-to-br from-indigo-500 via-sky-500 to-emerald-400 flex items-center justify-center text-white text-sm shadow-md"
        >
          SW
        </div>
      </div>
    </div>
  </header>
</template>
