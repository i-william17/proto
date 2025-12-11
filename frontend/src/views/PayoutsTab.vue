<script setup lang="ts">
import Card from '../components/ui/Card.vue';
import CardHeader from '../components/ui/Card.vue';
import CardContent from '../components/ui/Card.vue';
import Badge from '../components/ui/StatBadge.vue';
import Button from '../components/ui/Button.vue';

import { Download, Search, Filter } from 'lucide-vue-next';

// Currency helper
const formatCurrency = (n: number) =>
  'KES ' + n.toLocaleString('en-KE');

// =============================
// DATA
// =============================
const transactions = [
  { date: '2025-09-27', recipient: 'M-Pesa Winners (6x)', type: 'Prize', amount: 120000, status: 'paid', txnId: 'TXN-823491' },
  { date: '2025-09-27', recipient: 'Crew Shift A', type: 'Salary', amount: 230000, status: 'paid', txnId: 'TXN-823492' },
  { date: '2025-09-26', recipient: 'Hardware Vendor', type: 'Vendor Payment', amount: 1240000, status: 'paid', txnId: 'TXN-823390' },
  { date: '2025-09-25', recipient: 'Sponsor Refund', type: 'Escrow Release', amount: 500000, status: 'pending', txnId: 'TXN-823281' },
  { date: '2025-09-25', recipient: 'M-Pesa Winners (4x)', type: 'Prize', amount: 80000, status: 'paid', txnId: 'TXN-823280' },
  { date: '2025-09-24', recipient: 'Utilities Payment', type: 'Operating Expense', amount: 185000, status: 'paid', txnId: 'TXN-823179' },
  { date: '2025-09-24', recipient: 'Marketing Agency', type: 'Vendor Payment', amount: 850000, status: 'paid', txnId: 'TXN-823178' },
  { date: '2025-09-23', recipient: 'Crew Shift B', type: 'Salary', amount: 210000, status: 'paid', txnId: 'TXN-823077' },
];

// =============================
// COMPUTED TOTALS
// =============================
const totalPaid = transactions
  .filter(t => t.status === 'paid')
  .reduce((sum, t) => sum + t.amount, 0);

const totalPending = transactions
  .filter(t => t.status === 'pending')
  .reduce((sum, t) => sum + t.amount, 0);
</script>

<template>
  <div class="space-y-6">

    <!-- =============================================== -->
    <!-- SUMMARY CARDS -->
    <!-- =============================================== -->
    <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">
      
      <!-- Total Transactions -->
      <Card>
        <CardContent>
          <div class="text-sm text-gray-600">Total Transactions</div>
          <div class="text-3xl text-gray-900 mt-2">{{ transactions.length }}</div>
          <div class="text-sm text-gray-500 mt-1">Last 7 days</div>
        </CardContent>
      </Card>

      <!-- Total Paid -->
      <Card>
        <CardContent>
          <div class="text-sm text-gray-600">Total Paid Out</div>
          <div class="text-3xl text-green-600 mt-2">{{ formatCurrency(totalPaid) }}</div>
          <div class="text-sm text-gray-500 mt-1">Completed transactions</div>
        </CardContent>
      </Card>

      <!-- Pending -->
      <Card>
        <CardContent>
          <div class="text-sm text-gray-600">Pending Payouts</div>
          <div class="text-3xl text-orange-600 mt-2">{{ formatCurrency(totalPending) }}</div>
          <div class="text-sm text-gray-500 mt-1">Awaiting processing</div>
        </CardContent>
      </Card>

    </div>

    <!-- =============================================== -->
    <!-- TRANSACTIONS TABLE -->
    <!-- =============================================== -->
    <Card>
      <CardHeader>

        <!-- Header + Actions -->
        <div class="flex items-center justify-between">
          <div>
            <h3 class="text-lg text-gray-900">Payouts & Transactions</h3>
            <p class="text-sm text-gray-500 mt-1">Complete transaction history</p>
          </div>

          <div class="flex gap-2">
            <Button variant="outline" size="sm">
              <Filter class="w-4 h-4 mr-2" />
              Filter
            </Button>
            <Button variant="outline" size="sm">
              <Download class="w-4 h-4 mr-2" />
              Export
            </Button>
          </div>
        </div>

        <!-- Search bar -->
        <div class="mt-4">
          <div class="relative">
            <Search class="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-gray-400" />
            <input
              type="text"
              placeholder="Search transactions..."
              class="w-full pl-10 pr-4 py-2 border border-gray-300 rounded-lg text-sm focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>
        </div>

      </CardHeader>

      <CardContent class="p-0">

        <div class="overflow-x-auto">
          <table class="w-full">
            <thead>
              <tr class="border-b border-gray-200">
                <th class="text-left px-6 py-4 text-sm text-gray-600">Date</th>
                <th class="text-left px-6 py-4 text-sm text-gray-600">Recipient</th>
                <th class="text-left px-6 py-4 text-sm text-gray-600">Type</th>
                <th class="text-right px-6 py-4 text-sm text-gray-600">Amount</th>
                <th class="text-center px-6 py-4 text-sm text-gray-600">Status</th>
                <th class="text-left px-6 py-4 text-sm text-gray-600">Transaction ID</th>
              </tr>
            </thead>

            <tbody>
              <tr 
                v-for="(txn, index) in transactions" 
                :key="index"
                class="border-b border-gray-100 hover:bg-gray-50"
              >
                <td class="px-6 py-4">
                  <div class="text-sm text-gray-900">{{ txn.date }}</div>
                </td>

                <td class="px-6 py-4">
                  <div class="text-sm text-gray-900">{{ txn.recipient }}</div>
                </td>

                <td class="px-6 py-4">
                  <div class="text-sm text-gray-600">{{ txn.type }}</div>
                </td>

                <td class="px-6 py-4 text-right">
                  <div class="text-sm text-gray-900">{{ formatCurrency(txn.amount) }}</div>
                </td>

                <td class="px-6 py-4 text-center">
                  <Badge :variant="txn.status === 'paid' ? 'success' : 'warning'">
                    {{ txn.status === 'paid' ? 'Paid' : 'Pending' }}
                  </Badge>
                </td>

                <td class="px-6 py-4">
                  <div class="text-sm text-gray-600 font-mono">{{ txn.txnId }}</div>
                </td>
              </tr>
            </tbody>

          </table>
        </div>

      </CardContent>
    </Card>

  </div>
</template>
