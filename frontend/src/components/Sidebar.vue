<script setup lang="ts">
import {
  LayoutDashboard,
  Wallet,
  Clock,
  Trophy,
  Receipt,
  Users,
  FileBadge,
  FileBarChart,
  CheckCircle,
  Settings
} from "lucide-vue-next";

type TabType =
  | "overview"
  | "escrow"
  | "block-hours"
  | "reward-ladder"
  | "payouts"
  | "multi-sponsor"
  | "vat"
  | "ar-ap"
  | "approvals"
  | "settings";

interface Props {
  activeTab: TabType;
}

const props = defineProps<Props>();
const emit = defineEmits<{
  (e: "change-tab", tab: TabType): void;
}>();

// Map tabs to icon components
const navItems: { id: TabType; label: string; icon: any }[] = [
  { id: "overview",       label: "Overview",                icon: LayoutDashboard },
  { id: "escrow",         label: "Escrow & Invoices",       icon: Wallet },
  { id: "block-hours",    label: "Block Hour Payouts",      icon: Clock },
  { id: "reward-ladder",  label: "Reward Ladder",           icon: Trophy },
  { id: "payouts",        label: "Payouts & Transactions",  icon: Receipt },
  { id: "multi-sponsor",  label: "Multi-Sponsor Actions",   icon: Users },
  { id: "vat",            label: "VAT & Compliance",        icon: FileBadge },
  { id: "ar-ap",          label: "AR / AP Aging",           icon: FileBarChart },
  { id: "approvals",      label: "Approvals",               icon: CheckCircle },
  { id: "settings",       label: "Settings",                icon: Settings },
];

const handleClick = (tab: TabType) => {
  emit("change-tab", tab);
};
</script>

<template>
  <aside class="w-64 bg-slate-950 text-slate-100 flex flex-col">

    <!-- Top Branding -->
    <div class="px-4 py-5 border-b border-slate-800">
      <div class="flex items-center gap-3">
        <div class="text-xs text-slate-400">Accountant Portal</div>
      </div>
    </div>

    <!-- Navigation -->
    <nav class="flex-1 p-4 space-y-1 overflow-y-auto">
      <button
        v-for="item in navItems"
        :key="item.id"
        type="button"
        @click="handleClick(item.id)"
        class="w-full flex items-center gap-3 px-3 py-2 rounded-md text-sm transition-colors"
        :class="props.activeTab === item.id
          ? 'bg-slate-800 text-white'
          : 'text-slate-300 hover:bg-slate-900 hover:text-white'"
      >
        <!-- Icon -->
        <component
          :is="item.icon"
          class="w-5 h-5"
        />

        <!-- Label -->
        <span class="text-sm tracking-wide">
          {{ item.label }}
        </span>
      </button>
    </nav>

    <!-- Footer -->
    <div class="p-4 border-t border-slate-800">
      <div class="text-xs text-slate-400 text-center">
        © 2025 FinanceHub
      </div>
    </div>

  </aside>
</template>
