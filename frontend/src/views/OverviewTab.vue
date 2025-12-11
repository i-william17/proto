<script setup lang="ts">
import Card from '../components/ui/Card.vue';
import StatBadge from '../components/ui/StatBadge.vue';
import VueApexCharts from 'vue3-apexcharts';
import { DollarSign, TrendingUp, TrendingDown, AlertTriangle, CheckCircle, Clock } from 'lucide-vue-next';

// Utility formatting
const formatCurrency = (n: number) =>
  'KES ' + n.toLocaleString('en-KE');

// =======================
// DATA
// =======================

const revenueData = [
  { date: 'Nov 1', revenue: 42000, expenses: 15000 },
  { date: 'Nov 5', revenue: 45000, expenses: 14500 },
  { date: 'Nov 10', revenue: 38000, expenses: 16000 },
  { date: 'Nov 15', revenue: 51000, expenses: 13500 },
  { date: 'Nov 20', revenue: 48000, expenses: 15500 },
  { date: 'Nov 25', revenue: 55000, expenses: 14000 },
  { date: 'Nov 28', revenue: 52000, expenses: 13800 },
];

const scanData = [
  { block: 'Block 1', scans: 5800 },
  { block: 'Block 2', scans: 6200 },
  { block: 'Block 3', scans: 5400 },
  { block: 'Block 4', scans: 7100 },
  { block: 'Block 5', scans: 6800 },
  { block: 'Block 6', scans: 5900 },
  { block: 'Block 7', scans: 6150 },
];

const kpiData = [
  {
    title: 'Total Revenue (MTD)',
    value: formatCurrency(124500000),
    change: '+12.5%',
    positive: true,
    icon: DollarSign,
    color: 'blue',
  },
  {
    title: 'Expenses (MTD)',
    value: formatCurrency(41250000),
    change: '-3.2%',
    positive: false,
    icon: TrendingDown,
    color: 'green',
  },
  {
    title: 'Escrow Balance',
    value: formatCurrency(278000000),
    change: '+8.1%',
    positive: true,
    icon: DollarSign,
    color: 'purple',
  },
  {
    title: 'Unreleased Escrow',
    value: formatCurrency(115000000),
    change: '41.4%',
    positive: false,
    icon: Clock,
    color: 'orange',
  },
  {
    title: 'Total Scans Today',
    value: '42,350',
    change: '+18.2%',
    positive: true,
    icon: TrendingUp,
    color: 'teal',
  },
  {
    title: 'Winners Paid Today',
    value: '12',
    change: '+4',
    positive: true,
    icon: CheckCircle,
    color: 'indigo',
  },
];

// =======================
// CHART CONFIG: ApexCharts
// =======================

// Revenue vs Expenses
const lineSeries = [
  {
    name: 'Revenue',
    data: revenueData.map((d) => d.revenue),
  },
  {
    name: 'Expenses',
    data: revenueData.map((d) => d.expenses),
  },
];

const lineChart = {
  chart: { type: 'line', toolbar: { show: false } },
  xaxis: { categories: revenueData.map((d) => d.date) },
  stroke: { width: 3 },
  colors: ['#3b82f6', '#ef4444'],
  grid: { borderColor: '#f3f4f6' },
  markers: { size: 4 },
};

// Scans per Block
const barSeries = [
  {
    name: 'Scans',
    data: scanData.map((d) => d.scans),
  },
];

const barChart = {
  chart: { type: 'bar', toolbar: { show: false } },
  xaxis: { categories: scanData.map((d) => d.block) },
  colors: ['#8b5cf6'],
  plotOptions: { bar: { borderRadius: 6 } },
  grid: { borderColor: '#f3f4f6' },
};
</script>

<template>
  <div class="space-y-6">

    <!-- ========================= -->
    <!-- KPI CARDS -->
    <!-- ========================= -->
    <div class="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-3 gap-6">
      <Card v-for="(kpi, i) in kpiData" :key="i">
        <div class="p-4 flex items-start justify-between">
          <div>
            <p class="text-sm text-gray-600">{{ kpi.title }}</p>
            <p class="text-3xl text-gray-900 mt-2">{{ kpi.value }}</p>

            <div class="flex items-center gap-1 mt-2">
              <component
                :is="kpi.positive ? TrendingUp : TrendingDown"
                class="w-4 h-4"
                :class="kpi.positive ? 'text-green-600' : 'text-red-600'"
              />
              <span
                class="text-sm"
                :class="kpi.positive ? 'text-green-600' : 'text-red-600'"
              >
                {{ kpi.change }}
              </span>
              <span class="text-sm text-gray-500">vs last month</span>
            </div>
          </div>

          <!-- Icon background -->
          <div
            class="w-12 h-12 rounded-lg flex items-center justify-center"
            :class="{
              'bg-blue-100 text-blue-700': kpi.color === 'blue',
              'bg-green-100 text-green-700': kpi.color === 'green',
              'bg-purple-100 text-purple-700': kpi.color === 'purple',
              'bg-orange-100 text-orange-700': kpi.color === 'orange',
              'bg-teal-100 text-teal-700': kpi.color === 'teal',
              'bg-indigo-100 text-indigo-700': kpi.color === 'indigo',
            }"
          >
            <component :is="kpi.icon" class="w-6 h-6" />
          </div>
        </div>
      </Card>
    </div>

    <!-- ========================= -->
    <!-- CHARTS -->
    <!-- ========================= -->
    <div class="grid grid-cols-1 lg:grid-cols-2 gap-6">
      <!-- Revenue vs Expenses -->
      <Card padding="lg">
        <h3 class="text-lg text-gray-900">Revenue vs Expenses (30 Days)</h3>
        <p class="text-sm text-gray-500 mt-1">Daily revenue and expense tracking</p>

        <VueApexCharts
          type="line"
          height="300"
          :options="lineChart"
          :series="lineSeries"
          class="mt-4"
        />
      </Card>

      <!-- Scans per Block -->
      <Card padding="lg">
        <h3 class="text-lg text-gray-900">Scans per Block Hour (Last 7 Blocks)</h3>
        <p class="text-sm text-gray-500 mt-1">Block hour performance overview</p>

        <VueApexCharts
          type="bar"
          height="300"
          :options="barChart"
          :series="barSeries"
          class="mt-4"
        />
      </Card>
    </div>

    <!-- ========================= -->
    <!-- ALERTS SECTION -->
    <!-- ========================= -->
    <Card padding="lg">
      <h3 class="text-lg text-gray-900">System Alerts & Notifications</h3>

      <div class="space-y-4 mt-4">
        <!-- ALERT 1 -->
        <div class="flex gap-4 p-4 bg-yellow-50 border border-yellow-200 rounded-lg">
          <div class="w-10 h-10 bg-yellow-100 rounded-lg flex items-center justify-center">
            <AlertTriangle class="w-5 h-5 text-yellow-600" />
          </div>
          <div>
            <h4 class="text-sm text-gray-900">2 Anomalies Detected</h4>
            <p class="text-sm text-gray-600 mt-1">
              Duplicate scans identified in Block 3 (08:00–12:00). Review required.
            </p>
            <button class="text-sm text-yellow-700 hover:underline mt-2">
              Review Details →
            </button>
          </div>
        </div>

        <!-- ALERT 2 -->
        <div class="flex gap-4 p-4 bg-green-50 border border-green-200 rounded-lg">
          <div class="w-10 h-10 bg-green-100 rounded-lg flex items-center justify-center">
            <CheckCircle class="w-5 h-5 text-green-600" />
          </div>
          <div>
            <h4 class="text-sm text-gray-900">All M-Pesa Payouts Completed</h4>
            <p class="text-sm text-gray-600 mt-1">
              6 winner payouts processed successfully today.
              Total: {{ formatCurrency(120000) }}
            </p>
          </div>
        </div>

        <!-- ALERT 3 -->
        <div class="flex gap-4 p-4 bg-blue-50 border border-blue-200 rounded-lg">
          <div class="w-10 h-10 bg-blue-100 rounded-lg flex items-center justify-center">
            <Clock class="w-5 h-5 text-blue-600" />
          </div>
          <div>
            <h4 class="text-sm text-gray-900">VAT Export Ready for Review</h4>
            <p class="text-sm text-gray-600 mt-1">
              November VAT report is ready for KRA submission.
            </p>
            <button class="text-sm text-blue-700 hover:underline mt-2">
              Download Report →
            </button>
          </div>
        </div>
      </div>
    </Card>
  </div>
</template>

