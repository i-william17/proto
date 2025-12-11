<script setup lang="ts">
import Card from '../components/ui/Card.vue';
import CardHeader from '../components/ui/Card.vue';
import CardContent from '../components/ui/Card.vue';

import { Clock, Users, Trophy, DollarSign } from 'lucide-vue-next';

// Helper
const formatCurrency = (n: number) =>
  'KES ' + n.toLocaleString('en-KE');

// =======================
// DATA
// =======================

const blockPayouts = [
  { time: '08:00-12:00', scans: 10200, winners: 2, payout: 40000 },
  { time: '12:00-16:00', scans: 9850, winners: 1, payout: 20000 },
  { time: '16:00-20:00', scans: 11400, winners: 2, payout: 40000 },
];

const sponsorActions = [
  { sponsor: 'Safaricom', action: 'M-Pesa Winactie', scans: 8500, winners: 3, payout: 60000 },
  { sponsor: 'Coca-Cola', action: 'Free Drink', scans: 12300, winners: 0, payout: 0 },
  { sponsor: 'KFC', action: '20% Voucher', scans: 10650, winners: 2, payout: 40000 },
  { sponsor: 'Equity Bank', action: 'Gift Card Draw', scans: 5200, winners: 0, payout: 0 },
];
</script>

<template>
  <div class="space-y-6">

    <!-- ========================================================= -->
    <!-- BLOCK PAYOUT CARDS -->
    <!-- ========================================================= -->
    <div class="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-3 gap-6">
      <Card v-for="(block, i) in blockPayouts" :key="i">
        <CardContent>

          <!-- Header with Time -->
          <div class="flex items-center gap-3 mb-4">
            <div class="w-12 h-12 bg-blue-100 rounded-lg flex items-center justify-center">
              <Clock class="w-6 h-6 text-blue-600" />
            </div>

            <div>
              <div class="text-sm text-gray-600">Block Period</div>
              <div class="text-lg text-gray-900">{{ block.time }}</div>
            </div>
          </div>

          <!-- Metrics -->
          <div class="space-y-3 pt-4 border-t border-gray-200">

            <!-- Total Scans -->
            <div class="flex items-center justify-between">
              <div class="flex items-center gap-2 text-sm text-gray-600">
                <Users class="w-4 h-4" />
                <span>Total Scans</span>
              </div>
              <div class="text-sm text-gray-900">
                {{ block.scans.toLocaleString() }}
              </div>
            </div>

            <!-- Winners -->
            <div class="flex items-center justify-between">
              <div class="flex items-center gap-2 text-sm text-gray-600">
                <Trophy class="w-4 h-4" />
                <span>Winners</span>
              </div>
              <div class="text-sm text-gray-900">
                {{ block.winners }}
              </div>
            </div>

            <!-- Payout -->
            <div class="flex items-center justify-between pt-3 border-t border-gray-200">
              <div class="flex items-center gap-2 text-sm text-gray-600">
                <DollarSign class="w-4 h-4" />
                <span>Total Payout</span>
              </div>

              <div class="text-lg text-blue-600">
                {{ formatCurrency(block.payout) }}
              </div>
            </div>

          </div>
        </CardContent>
      </Card>
    </div>

    <!-- ========================================================= -->
    <!-- SUMMARY CARD -->
    <!-- ========================================================= -->
    <Card>
      <CardContent>
        <div class="grid grid-cols-2 sm:grid-cols-4 gap-6">

          <div>
            <div class="text-sm text-gray-600">Total Blocks Today</div>
            <div class="text-3xl text-gray-900 mt-2">3</div>
          </div>

          <div>
            <div class="text-sm text-gray-600">Total Scans</div>
            <div class="text-3xl text-gray-900 mt-2">
              {{
                blockPayouts.reduce((sum, b) => sum + b.scans, 0).toLocaleString()
              }}
            </div>
          </div>

          <div>
            <div class="text-sm text-gray-600">Total Winners</div>
            <div class="text-3xl text-gray-900 mt-2">
              {{
                blockPayouts.reduce((sum, b) => sum + b.winners, 0)
              }}
            </div>
          </div>

          <div>
            <div class="text-sm text-gray-600">Total Payouts</div>
            <div class="text-3xl text-blue-600 mt-2">
              {{
                formatCurrency(
                  blockPayouts.reduce((sum, b) => sum + b.payout, 0)
                )
              }}
            </div>
          </div>

        </div>
      </CardContent>
    </Card>

    <!-- ========================================================= -->
    <!-- SPONSOR ACTION TABLE -->
    <!-- ========================================================= -->
    <Card>
      <CardHeader>
        <h3 class="text-lg text-gray-900">Sponsor Action Breakdown</h3>
        <p class="text-sm text-gray-500 mt-1">Performance by sponsor and action type</p>
      </CardHeader>

      <CardContent class="p-0">
        <div class="overflow-x-auto">
          <table class="w-full">

            <thead>
              <tr class="border-b border-gray-200">
                <th class="text-left px-6 py-4 text-sm text-gray-600">Sponsor</th>
                <th class="text-left px-6 py-4 text-sm text-gray-600">Action Type</th>
                <th class="text-right px-6 py-4 text-sm text-gray-600">Scans</th>
                <th class="text-right px-6 py-4 text-sm text-gray-600">Winners</th>
                <th class="text-right px-6 py-4 text-sm text-gray-600">Total Payout</th>
              </tr>
            </thead>

            <tbody>
              <tr
                v-for="(entry, i) in sponsorActions"
                :key="i"
                class="border-b border-gray-100 hover:bg-gray-50"
              >
                <td class="px-6 py-4">
                  <div class="flex items-center gap-3">
                    <div
                      class="w-10 h-10 bg-gradient-to-br from-blue-500 to-purple-500 
                      rounded-lg flex items-center justify-center text-white text-sm"
                    >
                      {{ entry.sponsor.substring(0, 2) }}
                    </div>
                    <div class="text-sm text-gray-900">{{ entry.sponsor }}</div>
                  </div>
                </td>

                <td class="px-6 py-4 text-sm text-gray-900">
                  {{ entry.action }}
                </td>

                <td class="px-6 py-4 text-right text-sm text-gray-900">
                  {{ entry.scans.toLocaleString() }}
                </td>

                <td class="px-6 py-4 text-right text-sm text-gray-900">
                  {{ entry.winners }}
                </td>

                <td class="px-6 py-4 text-right text-sm text-gray-900">
                  {{ formatCurrency(entry.payout) }}
                </td>

              </tr>
            </tbody>

            <tfoot>
              <tr class="bg-gray-50">
                <td class="px-6 py-4 text-sm text-gray-900" colspan="2">Total</td>

                <td class="px-6 py-4 text-right text-sm text-gray-900">
                  {{ sponsorActions.reduce((s, a) => s + a.scans, 0).toLocaleString() }}
                </td>

                <td class="px-6 py-4 text-right text-sm text-gray-900">
                  {{ sponsorActions.reduce((s, a) => s + a.winners, 0) }}
                </td>

                <td class="px-6 py-4 text-right text-sm text-gray-900">
                  {{
                    formatCurrency(
                      sponsorActions.reduce((s, a) => s + a.payout, 0)
                    )
                  }}
                </td>
              </tr>
            </tfoot>

          </table>
        </div>
      </CardContent>
    </Card>

  </div>
</template>

