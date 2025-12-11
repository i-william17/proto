<script setup lang="ts">
import Card from '../components/ui/Card.vue';
import CardHeader from '../components/ui/Card.vue';
import CardContent from '../components/ui/Card.vue';

import { TrendingUp, TrendingDown } from 'lucide-vue-next';

const formatCurrency = (n: number) =>
  'KES ' + n.toLocaleString('en-KE');

// ========================
// DATA
// ========================
const accountsReceivable = [
  { customer: 'Safaricom', days0_30: 12500000, days31_60: 4500000, days61_90: 0, daysOver90: 0 },
  { customer: 'Coca-Cola', days0_30: 8500000, days31_60: 3200000, days61_90: 1800000, daysOver90: 0 },
  { customer: 'KFC', days0_30: 6250000, days31_60: 0, days61_90: 0, daysOver90: 0 },
  { customer: 'Equity Bank', days0_30: 0, days31_60: 4500000, days61_90: 2800000, daysOver90: 1200000 },
];

const accountsPayable = [
  { vendor: 'Hardware Supplier Inc', days0_30: 1500000, days31_60: 0, days61_90: 0, daysOver90: 0 },
  { vendor: 'Marketing Agency Co', days0_30: 850000, days31_60: 1200000, days61_90: 0, daysOver90: 0 },
  { vendor: 'Utilities Provider', days0_30: 320000, days31_60: 0, days61_90: 0, daysOver90: 0 },
  { vendor: 'Tech Solutions LLC', days0_30: 0, days31_60: 0, days61_90: 850000, daysOver90: 420000 },
];

// ========================
// COLOR LOGIC
// ========================
function getAgingColor(age: '0-30' | '31-60' | '61-90' | '>90', amount: number) {
  if (amount === 0) return 'bg-gray-50 text-gray-400';
  if (age === '0-30') return 'bg-green-50 text-green-700';
  if (age === '31-60') return 'bg-yellow-50 text-yellow-700';
  if (age === '61-90') return 'bg-orange-50 text-orange-700';
  return 'bg-red-50 text-red-700';
}

// ========================
// TOTALS
// ========================
const totalAR = accountsReceivable.reduce(
  (sum, ar) => sum + ar.days0_30 + ar.days31_60 + ar.days61_90 + ar.daysOver90,
  0
);

const totalAP = accountsPayable.reduce(
  (sum, ap) => sum + ap.days0_30 + ap.days31_60 + ap.days61_90 + ap.daysOver90,
  0
);
</script>

<template>
  <div class="space-y-6">

    <!-- ========================= -->
    <!-- SUMMARY CARDS -->
    <!-- ========================= -->
    <div class="grid grid-cols-1 sm:grid-cols-2 gap-6">

      <!-- RECEIVABLES CARD -->
      <Card>
        <CardContent>
          <div class="flex items-center gap-3">
            <div class="w-12 h-12 bg-green-100 rounded-lg flex items-center justify-center">
              <TrendingUp class="w-6 h-6 text-green-600" />
            </div>
            <div>
              <div class="text-sm text-gray-600">Total Accounts Receivable</div>
              <div class="text-3xl text-gray-900 mt-2">{{ formatCurrency(totalAR) }}</div>
              <div class="text-sm text-gray-500 mt-1">Money owed to us</div>
            </div>
          </div>
        </CardContent>
      </Card>

      <!-- PAYABLES CARD -->
      <Card>
        <CardContent>
          <div class="flex items-center gap-3">
            <div class="w-12 h-12 bg-orange-100 rounded-lg flex items-center justify-center">
              <TrendingDown class="w-6 h-6 text-orange-600" />
            </div>
            <div>
              <div class="text-sm text-gray-600">Total Accounts Payable</div>
              <div class="text-3xl text-gray-900 mt-2">{{ formatCurrency(totalAP) }}</div>
              <div class="text-sm text-gray-500 mt-1">Money we owe</div>
            </div>
          </div>
        </CardContent>
      </Card>

    </div>

    <!-- ========================= -->
    <!-- ACCOUNTS RECEIVABLE TABLE -->
    <!-- ========================= -->
    <Card>
      <CardHeader>
        <h3 class="text-lg text-gray-900">Accounts Receivable Aging</h3>
        <p class="text-sm text-gray-500 mt-1">Outstanding customer invoices by age</p>
      </CardHeader>

      <CardContent class="p-0">
        <div class="overflow-x-auto">
          <table class="w-full">

            <thead>
              <tr class="border-b border-gray-200">
                <th class="text-left px-6 py-4 text-sm text-gray-600">Customer</th>
                <th class="text-right px-6 py-4 text-sm text-gray-600">0-30 Days</th>
                <th class="text-right px-6 py-4 text-sm text-gray-600">31-60 Days</th>
                <th class="text-right px-6 py-4 text-sm text-gray-600">61-90 Days</th>
                <th class="text-right px-6 py-4 text-sm text-gray-600">&gt;90 Days</th>
                <th class="text-right px-6 py-4 text-sm text-gray-600">Total</th>
              </tr>
            </thead>

            <tbody>
              <tr
                v-for="(ar, index) in accountsReceivable"
                :key="index"
                class="border-b border-gray-100 hover:bg-gray-50"
              >
                <!-- Customer -->
                <td class="px-6 py-4">
                  <div class="flex items-center gap-3">
                    <div
                      class="w-10 h-10 bg-gradient-to-br from-blue-500 to-purple-500 rounded-lg flex items-center justify-center text-white text-sm"
                    >
                      {{ ar.customer.substring(0, 2) }}
                    </div>
                    <div class="text-sm text-gray-900">{{ ar.customer }}</div>
                  </div>
                </td>

                <!-- 0-30 -->
                <td class="px-6 py-4 text-right">
                  <div
                    class="inline-block px-3 py-1 rounded text-sm"
                    :class="getAgingColor('0-30', ar.days0_30)"
                  >
                    {{ formatCurrency(ar.days0_30) }}
                  </div>
                </td>

                <!-- 31-60 -->
                <td class="px-6 py-4 text-right">
                  <div
                    class="inline-block px-3 py-1 rounded text-sm"
                    :class="getAgingColor('31-60', ar.days31_60)"
                  >
                    {{ formatCurrency(ar.days31_60) }}
                  </div>
                </td>

                <!-- 61-90 -->
                <td class="px-6 py-4 text-right">
                  <div
                    class="inline-block px-3 py-1 rounded text-sm"
                    :class="getAgingColor('61-90', ar.days61_90)"
                  >
                    {{ formatCurrency(ar.days61_90) }}
                  </div>
                </td>

                <!-- over 90 -->
                <td class="px-6 py-4 text-right">
                  <div
                    class="inline-block px-3 py-1 rounded text-sm"
                    :class="getAgingColor('>90', ar.daysOver90)"
                  >
                    {{ formatCurrency(ar.daysOver90) }}
                  </div>
                </td>

                <!-- Total -->
                <td class="px-6 py-4 text-right">
                  <div class="text-sm text-gray-900">
                    {{
                      formatCurrency(
                        ar.days0_30 + ar.days31_60 + ar.days61_90 + ar.daysOver90
                      )
                    }}
                  </div>
                </td>
              </tr>
            </tbody>

            <!-- FOOTER TOTALS -->
            <tfoot>
              <tr class="bg-gray-50">
                <td class="px-6 py-4 text-sm text-gray-900">Total</td>

                <td class="px-6 py-4 text-right text-sm text-gray-900">
                  {{
                    formatCurrency(
                      accountsReceivable.reduce((sum, ar) => sum + ar.days0_30, 0)
                    )
                  }}
                </td>

                <td class="px-6 py-4 text-right text-sm text-gray-900">
                  {{
                    formatCurrency(
                      accountsReceivable.reduce((sum, ar) => sum + ar.days31_60, 0)
                    )
                  }}
                </td>

                <td class="px-6 py-4 text-right text-sm text-gray-900">
                  {{
                    formatCurrency(
                      accountsReceivable.reduce((sum, ar) => sum + ar.days61_90, 0)
                    )
                  }}
                </td>

                <td class="px-6 py-4 text-right text-sm text-gray-900">
                  {{
                    formatCurrency(
                      accountsReceivable.reduce((sum, ar) => sum + ar.daysOver90, 0)
                    )
                  }}
                </td>

                <td class="px-6 py-4 text-right text-sm text-gray-900">
                  {{ formatCurrency(totalAR) }}
                </td>
              </tr>
            </tfoot>

          </table>
        </div>
      </CardContent>
    </Card>

    <!-- ========================= -->
    <!-- ACCOUNTS PAYABLE TABLE -->
    <!-- ========================= -->
    <Card>
      <CardHeader>
        <h3 class="text-lg text-gray-900">Accounts Payable Aging</h3>
        <p class="text-sm text-gray-500 mt-1">Outstanding vendor bills by age</p>
      </CardHeader>

      <CardContent class="p-0">
        <div class="overflow-x-auto">
          <table class="w-full">

            <thead>
              <tr class="border-b border-gray-200">
                <th class="text-left px-6 py-4 text-sm text-gray-600">Vendor</th>
                <th class="text-right px-6 py-4 text-sm text-gray-600">0-30 Days</th>
                <th class="text-right px-6 py-4 text-sm text-gray-600">31-60 Days</th>
                <th class="text-right px-6 py-4 text-sm text-gray-600">61-90 Days</th>
                <th class="text-right px-6 py-4 text-sm text-gray-600">&gt;90 Days</th>
                <th class="text-right px-6 py-4 text-sm text-gray-600">Total</th>
              </tr>
            </thead>

            <tbody>
              <tr
                v-for="(ap, index) in accountsPayable"
                :key="index"
                class="border-b border-gray-100 hover:bg-gray-50"
              >
                <!-- Vendor -->
                <td class="px-6 py-4">
                  <div class="flex items-center gap-3">
                    <div
                      class="w-10 h-10 bg-gradient-to-br from-orange-500 to-red-500 rounded-lg flex items-center justify-center text-white text-sm"
                    >
                      {{ ap.vendor.substring(0, 2) }}
                    </div>
                    <div class="text-sm text-gray-900">{{ ap.vendor }}</div>
                  </div>
                </td>

                <!-- 0-30 -->
                <td class="px-6 py-4 text-right">
                  <div
                    class="inline-block px-3 py-1 rounded text-sm"
                    :class="getAgingColor('0-30', ap.days0_30)"
                  >
                    {{ formatCurrency(ap.days0_30) }}
                  </div>
                </td>

                <!-- 31-60 -->
                <td class="px-6 py-4 text-right">
                  <div
                    class="inline-block px-3 py-1 rounded text-sm"
                    :class="getAgingColor('31-60', ap.days31_60)"
                  >
                    {{ formatCurrency(ap.days31_60) }}
                  </div>
                </td>

                <!-- 61-90 -->
                <td class="px-6 py-4 text-right">
                  <div
                    class="inline-block px-3 py-1 rounded text-sm"
                    :class="getAgingColor('61-90', ap.days61_90)"
                  >
                    {{ formatCurrency(ap.days61_90) }}
                  </div>
                </td>

                <!-- Over 90 -->
                <td class="px-6 py-4 text-right">
                  <div
                    class="inline-block px-3 py-1 rounded text-sm"
                    :class="getAgingColor('>90', ap.daysOver90)"
                  >
                    {{ formatCurrency(ap.daysOver90) }}
                  </div>
                </td>

                <!-- Total -->
                <td class="px-6 py-4 text-right">
                  <div class="text-sm text-gray-900">
                    {{
                      formatCurrency(
                        ap.days0_30 + ap.days31_60 + ap.days61_90 + ap.daysOver90
                      )
                    }}
                  </div>
                </td>
              </tr>
            </tbody>

            <!-- FOOTER TOTALS -->
            <tfoot>
              <tr class="bg-gray-50">
                <td class="px-6 py-4 text-sm text-gray-900">Total</td>

                <td class="px-6 py-4 text-right text-sm text-gray-900">
                  {{
                    formatCurrency(
                      accountsPayable.reduce((sum, ap) => sum + ap.days0_30, 0)
                    )
                  }}
                </td>

                <td class="px-6 py-4 text-right text-sm text-gray-900">
                  {{
                    formatCurrency(
                      accountsPayable.reduce((sum, ap) => sum + ap.days31_60, 0)
                    )
                  }}
                </td>

                <td class="px-6 py-4 text-right text-sm text-gray-900">
                  {{
                    formatCurrency(
                      accountsPayable.reduce((sum, ap) => sum + ap.days61_90, 0)
                    )
                  }}
                </td>

                <td class="px-6 py-4 text-right text-sm text-gray-900">
                  {{
                    formatCurrency(
                      accountsPayable.reduce((sum, ap) => sum + ap.daysOver90, 0)
                    )
                  }}
                </td>

                <td class="px-6 py-4 text-right text-sm text-gray-900">
                  {{ formatCurrency(totalAP) }}
                </td>
              </tr>
            </tfoot>

          </table>
        </div>
      </CardContent>
    </Card>

  </div>
</template>
