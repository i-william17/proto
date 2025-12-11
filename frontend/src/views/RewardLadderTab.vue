<script setup lang="ts">
import Card from '../components/ui/Card.vue';
import CardHeader from '../components/ui/Card.vue';
import CardContent from '../components/ui/Card.vue';
import Badge from '../components/ui/StatBadge.vue';
import { Trophy, CheckCircle, Clock, Award } from 'lucide-vue-next';

// Currency helper
const formatCurrency = (n: number) =>
  'KES ' + n.toLocaleString('en-KE');

// ======================================
// DATA
// ======================================
const rewardTiers = [
  { 
    name: 'Jackpot Meal', 
    value: 50000, 
    max: 1, 
    awarded: 1, 
    remaining: 0,
    proofSource: 'NeoCard-ID'
  },
  { 
    name: 'Premium Meal', 
    value: 20000, 
    max: 2, 
    awarded: 1, 
    remaining: 1,
    proofSource: 'Scanlog'
  },
  { 
    name: 'Snack Menu', 
    value: 10000, 
    max: 5, 
    awarded: 3, 
    remaining: 2,
    proofSource: 'QR Proof'
  },
  { 
    name: 'Bonus Fries', 
    value: 5000, 
    max: 10, 
    awarded: 7, 
    remaining: 3,
    proofSource: 'Dashboard Log'
  },
];

const totalValue = rewardTiers.reduce((s, t) => s + (t.value * t.max), 0);
const awardedValue = rewardTiers.reduce((s, t) => s + (t.value * t.awarded), 0);
const remainingValue = totalValue - awardedValue;
</script>

<template>
  <div class="space-y-6">

    <!-- =============================================== -->
    <!-- SUMMARY CARDS -->
    <!-- =============================================== -->
    <div class="grid grid-cols-1 sm:grid-cols-2 xl:grid-cols-4 gap-6">

      <!-- Total Prize Pool -->
      <Card>
        <CardContent>
          <div class="flex items-center gap-3">
            <div class="w-12 h-12 bg-purple-100 rounded-lg flex items-center justify-center">
              <Trophy class="w-6 h-6 text-purple-600" />
            </div>
            <div>
              <div class="text-sm text-gray-600">Total Prize Pool</div>
              <div class="text-2xl text-gray-900 mt-1">{{ formatCurrency(totalValue) }}</div>
            </div>
          </div>
        </CardContent>
      </Card>

      <!-- Awarded -->
      <Card>
        <CardContent>
          <div class="flex items-center gap-3">
            <div class="w-12 h-12 bg-green-100 rounded-lg flex items-center justify-center">
              <CheckCircle class="w-6 h-6 text-green-600" />
            </div>
            <div>
              <div class="text-sm text-gray-600">Awarded</div>
              <div class="text-2xl text-green-600 mt-1">{{ formatCurrency(awardedValue) }}</div>
            </div>
          </div>
        </CardContent>
      </Card>

      <!-- Remaining -->
      <Card>
        <CardContent>
          <div class="flex items-center gap-3">
            <div class="w-12 h-12 bg-orange-100 rounded-lg flex items-center justify-center">
              <Clock class="w-6 h-6 text-orange-600" />
            </div>
            <div>
              <div class="text-sm text-gray-600">Remaining</div>
              <div class="text-2xl text-orange-600 mt-1">{{ formatCurrency(remainingValue) }}</div>
            </div>
          </div>
        </CardContent>
      </Card>

      <!-- Prize Tiers -->
      <Card>
        <CardContent>
          <div class="flex items-center gap-3">
            <div class="w-12 h-12 bg-blue-100 rounded-lg flex items-center justify-center">
              <Award class="w-6 h-6 text-blue-600" />
            </div>
            <div>
              <div class="text-sm text-gray-600">Prize Tiers</div>
              <div class="text-2xl text-gray-900 mt-1">{{ rewardTiers.length }}</div>
            </div>
          </div>
        </CardContent>
      </Card>

    </div>

    <!-- =============================================== -->
    <!-- REWARD LADDER -->
    <!-- =============================================== -->
    <Card>
      <CardHeader>
        <h3 class="text-lg text-gray-900">Prize Tier Ladder</h3>
        <p class="text-sm text-gray-500 mt-1">Current status of all reward tiers</p>
      </CardHeader>

      <CardContent class="space-y-4">

        <div
          v-for="(tier, index) in rewardTiers"
          :key="index"
          class="p-6 rounded-lg border-2"
          :class="tier.remaining === 0 ? 'bg-gray-50 border-gray-300' : 'bg-white border-blue-200'"
        >
          <!-- Header Section -->
          <div class="flex items-start justify-between mb-4">

            <!-- Icon + Name -->
            <div class="flex items-center gap-4">
              <div
                class="w-14 h-14 rounded-lg flex items-center justify-center"
                :class="{
                  'bg-gradient-to-br from-yellow-400 to-orange-500': index === 0,
                  'bg-gradient-to-br from-purple-400 to-pink-500': index === 1,
                  'bg-gradient-to-br from-blue-400 to-cyan-500': index === 2,
                  'bg-gradient-to-br from-green-400 to-teal-500': index === 3
                }"
              >
                <Trophy class="w-7 h-7 text-white" />
              </div>

              <div>
                <div class="text-lg text-gray-900">{{ tier.name }}</div>
                <div class="text-sm text-gray-600 mt-1">
                  Prize Value:
                  <span class="text-gray-900">{{ formatCurrency(tier.value) }}</span>
                </div>
              </div>
            </div>

            <!-- Status Badge -->
            <Badge :variant="tier.remaining === 0 ? 'success' : 'info'">
              {{ tier.remaining === 0 ? 'Fully Awarded' : 'Active' }}
            </Badge>
          </div>

          <!-- Stats Grid -->
          <div class="grid grid-cols-1 sm:grid-cols-4 gap-4 mb-4">

            <div class="text-center p-3 bg-gray-50 rounded-lg">
              <div class="text-xs text-gray-600">Max Available</div>
              <div class="text-xl text-gray-900 mt-1">{{ tier.max }}</div>
            </div>

            <div class="text-center p-3 bg-green-50 rounded-lg">
              <div class="text-xs text-gray-600">Awarded</div>
              <div class="text-xl text-green-600 mt-1">{{ tier.awarded }}</div>
            </div>

            <div class="text-center p-3 bg-orange-50 rounded-lg">
              <div class="text-xs text-gray-600">Remaining</div>
              <div class="text-xl text-orange-600 mt-1">{{ tier.remaining }}</div>
            </div>

            <div class="text-center p-3 bg-blue-50 rounded-lg">
              <div class="text-xs text-gray-600">Total Value</div>
              <div class="text-xl text-blue-600 mt-1">
                {{ formatCurrency(tier.value * tier.max) }}
              </div>
            </div>

          </div>

          <!-- Progress -->
          <div class="space-y-2">
            <div class="flex items-center justify-between text-sm">
              <span class="text-gray-600">Award Progress</span>
              <span class="text-gray-900">
                {{ ((tier.awarded / tier.max) * 100).toFixed(0) }}%
              </span>
            </div>

            <div class="w-full h-3 bg-gray-200 rounded-full overflow-hidden">
              <div
                class="h-full rounded-full transition-all"
                :class="tier.remaining === 0 ? 'bg-green-500' : 'bg-blue-500'"
                :style="{ width: ((tier.awarded / tier.max) * 100) + '%' }"
              />
            </div>
          </div>

          <!-- Footer -->
          <div class="mt-4 pt-4 border-t border-gray-200 flex items-center justify-between">
            <div class="flex items-center gap-2">
              <div class="text-xs text-gray-600">Proof Source:</div>
              <Badge variant="default">{{ tier.proofSource }}</Badge>
            </div>

            <button class="text-sm text-blue-600 hover:text-blue-700">
              View Details →
            </button>
          </div>

        </div>

      </CardContent>
    </Card>

  </div>
</template>
