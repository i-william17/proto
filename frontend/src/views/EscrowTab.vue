<script setup lang="ts">
import Card from '../components/ui/Card.vue';
import Badge from '../components/ui/StatBadge.vue';
import Button from '../components/ui/Button.vue';

import { Download, FileText, ExternalLink } from 'lucide-vue-next';

// Utility
const formatCurrency = (n: number) =>
  'KES ' + n.toLocaleString('en-KE');

// =========================================
// DATA
// =========================================

const escrowAccounts = [
  { sponsor: 'Safaricom', balance: 50000000, released: 20000000, pending: 30000000 },
  { sponsor: 'Coca-Cola', balance: 35000000, released: 15000000, pending: 20000000 },
  { sponsor: 'KFC', balance: 27500000, released: 12500000, pending: 15000000 },
  { sponsor: 'Equity Bank', balance: 40000000, released: 25000000, pending: 15000000 },
];

const invoices = [
  { id: 'INV-2025-001', sponsor: 'Safaricom', amount: 12500000, status: 'paid', date: '2025-11-20' },
  { id: 'INV-2025-002', sponsor: 'Coca-Cola', amount: 8500000, status: 'pending', date: '2025-11-22' },
  { id: 'INV-2025-003', sponsor: 'KFC', amount: 6250000, status: 'paid', date: '2025-11-18' },
  { id: 'INV-2025-004', sponsor: 'Equity Bank', amount: 9500000, status: 'overdue', date: '2025-11-10' },
  { id: 'INV-2025-005', sponsor: 'Safaricom', amount: 14500000, status: 'paid', date: '2025-11-25' },
  { id: 'INV-2025-006', sponsor: 'Coca-Cola', amount: 7200000, status: 'pending', date: '2025-11-26' },
];
</script>

<template>
  <div class="space-y-6">

    <!-- ======================================================= -->
    <!-- ESCROW ACCOUNTS TABLE -->
    <!-- ======================================================= -->

    <Card>
      <div class="flex items-center justify-between p-6 border-b border-gray-200">
        <div>
          <h3 class="text-lg text-gray-900">Escrow Accounts per Sponsor</h3>
          <p class="text-sm text-gray-500 mt-1">Current escrow balances and allocation</p>
        </div>

        <Button variant="outline" size="sm">
          <Download class="w-4 h-4 mr-2" />
          Export Report
        </Button>
      </div>

      <div class="overflow-x-auto">
        <table class="w-full">
          <thead>
            <tr class="border-b border-gray-200">
              <th class="text-left px-6 py-4 text-sm text-gray-600">Sponsor</th>
              <th class="text-right px-6 py-4 text-sm text-gray-600">Escrow Balance</th>
              <th class="text-right px-6 py-4 text-sm text-gray-600">Released</th>
              <th class="text-right px-6 py-4 text-sm text-gray-600">Pending</th>
              <th class="text-center px-6 py-4 text-sm text-gray-600">Status</th>
            </tr>
          </thead>

          <tbody>
            <tr
              v-for="(account, index) in escrowAccounts"
              :key="index"
              class="border-b border-gray-100 hover:bg-gray-50"
            >
              <td class="px-6 py-4">
                <div class="flex items-center gap-3">
                  <div
                    class="w-10 h-10 bg-gradient-to-br from-blue-500 to-purple-500 rounded-lg flex items-center justify-center text-white text-sm"
                  >
                    {{ account.sponsor.substring(0, 2) }}
                  </div>
                  <div>
                    <div class="text-sm text-gray-900">{{ account.sponsor }}</div>
                    <div class="text-xs text-gray-500">Active Sponsor</div>
                  </div>
                </div>
              </td>

              <td class="px-6 py-4 text-right">
                <div class="text-sm text-gray-900">
                  {{ formatCurrency(account.balance) }}
                </div>
              </td>

              <td class="px-6 py-4 text-right">
                <div class="text-sm text-green-600">
                  {{ formatCurrency(account.released) }}
                </div>
                <div class="text-xs text-gray-500">
                  {{ ((account.released / account.balance) * 100).toFixed(1) }}%
                </div>
              </td>

              <td class="px-6 py-4 text-right">
                <div class="text-sm text-orange-600">
                  {{ formatCurrency(account.pending) }}
                </div>
              </td>

              <td class="px-6 py-4 text-center">
                <Badge :variant="account.pending > 0 ? 'warning' : 'success'">
                  {{ account.pending > 0 ? 'Pending Release' : 'Fully Released' }}
                </Badge>
              </td>
            </tr>
          </tbody>

          <tfoot>
            <tr class="bg-gray-50">
              <td class="px-6 py-4 text-sm text-gray-900">Total</td>

              <td class="px-6 py-4 text-right text-sm text-gray-900">
                {{ formatCurrency(escrowAccounts.reduce((s, a) => s + a.balance, 0)) }}
              </td>

              <td class="px-6 py-4 text-right text-sm text-gray-900">
                {{ formatCurrency(escrowAccounts.reduce((s, a) => s + a.released, 0)) }}
              </td>

              <td class="px-6 py-4 text-right text-sm text-gray-900">
                {{ formatCurrency(escrowAccounts.reduce((s, a) => s + a.pending, 0)) }}
              </td>

              <td></td>
            </tr>
          </tfoot>
        </table>
      </div>
    </Card>

    <!-- ======================================================= -->
    <!-- INVOICES TABLE -->
    <!-- ======================================================= -->

    <Card>
      <div class="flex items-center justify-between p-6 border-b border-gray-200">
        <div>
          <h3 class="text-lg text-gray-900">Invoices Overview</h3>
          <p class="text-sm text-gray-500 mt-1">Recent sponsor invoices and payment status</p>
        </div>

        <div class="flex gap-2">
          <Button variant="outline" size="sm">
            <FileText class="w-4 h-4 mr-2" />
            Export PDF
          </Button>

          <Button variant="outline" size="sm">
            <Download class="w-4 h-4 mr-2" />
            Export CSV
          </Button>

          <Button variant="primary" size="sm">
            <ExternalLink class="w-4 h-4 mr-2" />
            View Ledger
          </Button>
        </div>
      </div>

      <div class="overflow-x-auto">
        <table class="w-full">
          <thead>
            <tr class="border-b border-gray-200">
              <th class="text-left px-6 py-4 text-sm text-gray-600">Invoice #</th>
              <th class="text-left px-6 py-4 text-sm text-gray-600">Sponsor</th>
              <th class="text-left px-6 py-4 text-sm text-gray-600">Date</th>
              <th class="text-right px-6 py-4 text-sm text-gray-600">Amount</th>
              <th class="text-center px-6 py-4 text-sm text-gray-600">Status</th>
              <th class="text-center px-6 py-4 text-sm text-gray-600">Actions</th>
            </tr>
          </thead>

          <tbody>
            <tr
              v-for="(invoice, index) in invoices"
              :key="index"
              class="border-b border-gray-100 hover:bg-gray-50"
            >
              <td class="px-6 py-4">
                <div class="text-sm text-gray-900">{{ invoice.id }}</div>
              </td>

              <td class="px-6 py-4">
                <div class="text-sm text-gray-900">{{ invoice.sponsor }}</div>
              </td>

              <td class="px-6 py-4">
                <div class="text-sm text-gray-600">{{ invoice.date }}</div>
              </td>

              <td class="px-6 py-4 text-right">
                <div class="text-sm text-gray-900">{{ formatCurrency(invoice.amount) }}</div>
              </td>

              <td class="px-6 py-4 text-center">
                <Badge
                  :variant="invoice.status === 'paid'
                    ? 'success'
                    : invoice.status === 'pending'
                    ? 'warning'
                    : 'error'"
                >
                  {{ invoice.status === 'paid'
                    ? 'Paid'
                    : invoice.status === 'pending'
                    ? 'Pending'
                    : 'Overdue' }}
                </Badge>
              </td>

              <td class="px-6 py-4 text-center">
                <button class="text-sm text-blue-600 hover:text-blue-700">
                  View
                </button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </Card>
  </div>
</template>
