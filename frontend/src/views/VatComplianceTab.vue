<script setup lang="ts">
import Card from '../components/ui/Card.vue';
import CardHeader from '../components/ui/Card.vue';
import CardContent from '../components/ui/Card.vue';
import Badge from '../components/ui/StatBadge.vue';
import Button from '../components/ui/Button.vue';

import { Receipt, CheckCircle, Clock, Download, FileCheck } from 'lucide-vue-next';

// Currency helper
const formatCurrency = (n: number) =>
  'KES ' + n.toLocaleString('en-KE');

// =========================
// DATA
// =========================
const vatData = {
  collected: 16250000,
  paid: 9850000,
  due: 6400000,
};

const complianceItems = [
  { 
    name: 'KRA VAT Return', 
    status: 'ready', 
    description: 'Monthly VAT return ready for submission',
    dueDate: '2025-12-05'
  },
  { 
    name: 'Escrow Release Backups', 
    status: 'complete', 
    description: 'All escrow release documentation attached',
    dueDate: '2025-11-30'
  },
  { 
    name: 'Audit Trail Export', 
    status: 'complete', 
    description: 'Transaction logs up-to-date and exported',
    dueDate: '2025-11-28'
  },
  { 
    name: 'Sponsor Reports', 
    status: 'complete', 
    description: 'All sponsor activity reports completed',
    dueDate: '2025-11-28'
  },
];
</script>

<template>
  <div class="space-y-6">

    <!-- =============================== -->
    <!-- VAT SUMMARY CARDS -->
    <!-- =============================== -->
    <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-6">

      <!-- Collected -->
      <Card>
        <CardContent>
          <div class="flex items-center gap-3">
            <div class="w-12 h-12 bg-blue-100 rounded-lg flex items-center justify-center">
              <Receipt class="w-6 h-6 text-blue-600" />
            </div>

            <div>
              <div class="text-sm text-gray-600">VAT Collected</div>
              <div class="text-3xl text-gray-900 mt-2">
                {{ formatCurrency(vatData.collected) }}
              </div>
              <div class="text-sm text-gray-500 mt-1">This month</div>
            </div>
          </div>
        </CardContent>
      </Card>

      <!-- Paid -->
      <Card>
        <CardContent>
          <div class="flex items-center gap-3">
            <div class="w-12 h-12 bg-green-100 rounded-lg flex items-center justify-center">
              <CheckCircle class="w-6 h-6 text-green-600" />
            </div>

            <div>
              <div class="text-sm text-gray-600">VAT Paid</div>
              <div class="text-3xl text-green-600 mt-2">
                {{ formatCurrency(vatData.paid) }}
              </div>
              <div class="text-sm text-gray-500 mt-1">Paid to vendors</div>
            </div>
          </div>
        </CardContent>
      </Card>

      <!-- Due -->
      <Card>
        <CardContent>
          <div class="flex items-center gap-3">
            <div class="w-12 h-12 bg-orange-100 rounded-lg flex items-center justify-center">
              <Clock class="w-6 h-6 text-orange-600" />
            </div>

            <div>
              <div class="text-sm text-gray-600">VAT Due</div>
              <div class="text-3xl text-orange-600 mt-2">
                {{ formatCurrency(vatData.due) }}
              </div>
              <div class="text-sm text-gray-500 mt-1">Due by Dec 5, 2025</div>
            </div>
          </div>
        </CardContent>
      </Card>

    </div>

    <!-- =============================== -->
    <!-- VAT BREAKDOWN -->
    <!-- =============================== -->
    <Card>
      <CardHeader>
        <div class="flex items-center justify-between">
          <div>
            <h3 class="text-lg text-gray-900">VAT Calculation Breakdown</h3>
            <p class="text-sm text-gray-500 mt-1">November 2025 VAT summary</p>
          </div>

          <Button variant="primary" size="sm">
            <Download class="w-4 h-4 mr-2" />
            Download VAT Report
          </Button>
        </div>
      </CardHeader>

      <CardContent>

        <div class="space-y-4">

          <!-- Output VAT -->
          <div class="flex items-center justify-between p-4 bg-gray-50 rounded-lg">
            <div>
              <div class="text-sm text-gray-600">Output VAT (Sales)</div>
              <div class="text-xs text-gray-500 mt-1">VAT charged on sales</div>
            </div>
            <div class="text-xl text-gray-900">
              {{ formatCurrency(vatData.collected) }}
            </div>
          </div>

          <!-- Input VAT -->
          <div class="flex items-center justify-between p-4 bg-gray-50 rounded-lg">
            <div>
              <div class="text-sm text-gray-600">Input VAT (Purchases)</div>
              <div class="text-xs text-gray-500 mt-1">VAT paid on purchases</div>
            </div>
            <div class="text-xl text-gray-900">
              -{{ formatCurrency(vatData.paid) }}
            </div>
          </div>

          <div class="h-px bg-gray-300"></div>

          <!-- Net VAT -->
          <div class="flex items-center justify-between p-4 bg-orange-50 rounded-lg border-2 border-orange-200">
            <div>
              <div class="text-sm text-gray-900">Net VAT Payable</div>
              <div class="text-xs text-gray-600 mt-1">Amount due to KRA</div>
            </div>

            <div class="text-2xl text-orange-600">
              {{ formatCurrency(vatData.due) }}
            </div>
          </div>

        </div>

      </CardContent>
    </Card>

    <!-- =============================== -->
    <!-- COMPLIANCE CHECKLIST -->
    <!-- =============================== -->
    <Card>
      <CardHeader>
        <h3 class="text-lg text-gray-900">Compliance Checklist</h3>
        <p class="text-sm text-gray-500 mt-1">
          Required documentation and reports
        </p>
      </CardHeader>

      <CardContent>
        <div class="space-y-4">

          <div 
            v-for="(item, index) in complianceItems"
            :key="index"
            :class="[
              'p-5 rounded-lg border-2',
              item.status === 'complete'
                ? 'bg-green-50 border-green-200'
                : item.status === 'ready'
                ? 'bg-blue-50 border-blue-200'
                : 'bg-gray-50 border-gray-200'
            ]"
          >
            <div class="flex items-start justify-between">

              <!-- Left -->
              <div class="flex items-start gap-4 flex-1">

                <!-- Icon -->
                <div
                  class="w-12 h-12 rounded-lg flex items-center justify-center flex-shrink-0"
                  :class="{
                    'bg-green-100': item.status === 'complete',
                    'bg-blue-100': item.status === 'ready',
                    'bg-gray-100': item.status === 'pending'
                  }"
                >
                  <CheckCircle
                    v-if="item.status === 'complete'"
                    class="w-6 h-6 text-green-600"
                  />
                  <FileCheck
                    v-else-if="item.status === 'ready'"
                    class="w-6 h-6 text-blue-600"
                  />
                  <Clock
                    v-else
                    class="w-6 h-6 text-gray-600"
                  />
                </div>

                <!-- Details -->
                <div class="flex-1">
                  <div class="flex items-center gap-3">
                    <h4 class="text-sm text-gray-900">{{ item.name }}</h4>

                    <Badge
                      :variant="
                        item.status === 'complete'
                          ? 'success'
                          : item.status === 'ready'
                          ? 'info'
                          : 'default'
                      "
                    >
                      {{ item.status === 'complete'
                        ? 'Complete'
                        : item.status === 'ready'
                        ? 'Ready'
                        : 'Pending'
                      }}
                    </Badge>
                  </div>

                  <p class="text-sm text-gray-600 mt-1">{{ item.description }}</p>

                  <div class="text-xs text-gray-500 mt-2">
                    Due: {{ item.dueDate }}
                  </div>
                </div>
              </div>

              <!-- Download Button -->
              <Button
                v-if="item.status === 'complete' || item.status === 'ready'"
                variant="outline"
                size="sm"
              >
                <Download class="w-4 h-4 mr-2" />
                Download
              </Button>

            </div>
          </div>

        </div>
      </CardContent>
    </Card>

  </div>
</template>
