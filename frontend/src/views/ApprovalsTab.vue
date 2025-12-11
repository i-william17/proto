<script setup lang="ts">
import Card from '../components/ui/Card.vue';
import CardHeader from '../components/ui/Card.vue';
import CardContent from '../components/ui/Card.vue';
import Button from '../components/ui/Button.vue';
import Badge from '../components/ui/StatBadge.vue';

import {
  Clock,
  DollarSign,
  User,
  CheckCircle,
  XCircle
} from 'lucide-vue-next';

const formatCurrency = (value: number) =>
  'KES ' + value.toLocaleString('en-KE');

const approvalRequests = [
  {
    id: 'APR-2025-001',
    type: 'Escrow Release',
    requester: 'John Kamau',
    requesterRole: 'Account Manager',
    amount: 2500000,
    status: 'pending',
    date: '2025-11-27',
    description: 'Safaricom escrow release for completed campaign',
    priority: 'high'
  },
  {
    id: 'APR-2025-002',
    type: 'Vendor Payment',
    requester: 'Sarah Wanjiku',
    requesterRole: 'Operations Manager',
    amount: 850000,
    status: 'pending',
    date: '2025-11-27',
    description: 'Marketing agency invoice payment',
    priority: 'medium'
  },
  {
    id: 'APR-2025-003',
    type: 'Prize Payout Override',
    requester: 'Michael Omondi',
    requesterRole: 'Customer Support',
    amount: 50000,
    status: 'pending',
    date: '2025-11-26',
    description: 'Manual prize payout for technical issue',
    priority: 'high'
  },
  {
    id: 'APR-2025-004',
    type: 'Expense Reimbursement',
    requester: 'Emily Achieng',
    requesterRole: 'Field Technician',
    amount: 125000,
    status: 'approved',
    date: '2025-11-25',
    description: 'Hardware purchase reimbursement',
    priority: 'low'
  },
  {
    id: 'APR-2025-005',
    type: 'Budget Adjustment',
    requester: 'David Mwangi',
    requesterRole: 'Finance Director',
    amount: 1500000,
    status: 'rejected',
    date: '2025-11-24',
    description: 'Q4 marketing budget increase',
    priority: 'medium'
  },
];

const pendingCount = approvalRequests.filter(r => r.status === 'pending').length;

const pendingAmount = approvalRequests
  .filter(r => r.status === 'pending')
  .reduce((sum, r) => sum + r.amount, 0);

function getPriorityColor(priority: string) {
  if (priority === 'high') return 'bg-red-100 text-red-700';
  if (priority === 'medium') return 'bg-yellow-100 text-yellow-700';
  return 'bg-gray-100 text-gray-700';
}
</script>

<template>
  <div class="space-y-6">

    <!-- ======================= -->
    <!-- SUMMARY CARDS -->
    <!-- ======================= -->
    <div class="grid grid-cols-1 sm:grid-cols-3 gap-6">

      <!-- Pending Approvals -->
      <Card>
        <CardContent>
          <div class="flex items-center gap-3">
            <div class="w-12 h-12 bg-orange-100 rounded-lg flex items-center justify-center">
              <Clock class="w-6 h-6 text-orange-600" />
            </div>
            <div>
              <div class="text-sm text-gray-600">Pending Approvals</div>
              <div class="text-3xl text-gray-900 mt-2">{{ pendingCount }}</div>
              <div class="text-sm text-gray-500 mt-1">Awaiting review</div>
            </div>
          </div>
        </CardContent>
      </Card>

      <!-- Pending Amount -->
      <Card>
        <CardContent>
          <div class="flex items-center gap-3">
            <div class="w-12 h-12 bg-blue-100 rounded-lg flex items-center justify-center">
              <DollarSign class="w-6 h-6 text-blue-600" />
            </div>
            <div>
              <div class="text-sm text-gray-600">Pending Amount</div>
              <div class="text-3xl text-blue-600 mt-2">
                {{ formatCurrency(pendingAmount) }}
              </div>
              <div class="text-sm text-gray-500 mt-1">Total value</div>
            </div>
          </div>
        </CardContent>
      </Card>

      <!-- Approved Today -->
      <Card>
        <CardContent>
          <div class="flex items-center gap-3">
            <div class="w-12 h-12 bg-green-100 rounded-lg flex items-center justify-center">
              <CheckCircle class="w-6 h-6 text-green-600" />
            </div>
            <div>
              <div class="text-sm text-gray-600">Approved Today</div>
              <div class="text-3xl text-gray-900 mt-2">3</div>
              <div class="text-sm text-gray-500 mt-1">Processed requests</div>
            </div>
          </div>
        </CardContent>
      </Card>

    </div>

    <!-- ======================= -->
    <!-- APPROVAL REQUEST LIST -->
    <!-- ======================= -->
    <div class="space-y-4">
      <Card
        v-for="(request, index) in approvalRequests"
        :key="index"
      >
        <CardContent>
          <div class="flex items-start justify-between">

            <!-- LEFT SIDE -->
            <div class="flex items-start gap-4 flex-1">

              <!-- Icon -->
              <div
                class="w-14 h-14 rounded-lg flex items-center justify-center"
                :class="{
                  'bg-orange-100': request.status === 'pending',
                  'bg-green-100': request.status === 'approved',
                  'bg-red-100': request.status === 'rejected'
                }"
              >
                <Clock
                  v-if="request.status === 'pending'"
                  class="w-7 h-7 text-orange-600"
                />
                <CheckCircle
                  v-if="request.status === 'approved'"
                  class="w-7 h-7 text-green-600"
                />
                <XCircle
                  v-if="request.status === 'rejected'"
                  class="w-7 h-7 text-red-600"
                />
              </div>

              <!-- Details -->
              <div class="flex-1">
                <div class="flex items-center gap-3 mb-2">
                  <h4 class="text-lg text-gray-900">{{ request.type }}</h4>

                  <!-- Status Badge -->
                  <Badge
                    :variant="
                      request.status === 'approved'
                        ? 'success'
                        : request.status === 'rejected'
                        ? 'error'
                        : 'warning'
                    "
                  >
                    {{ request.status.charAt(0).toUpperCase() + request.status.slice(1) }}
                  </Badge>

                  <!-- Priority -->
                  <span
                    class="text-xs px-2 py-1 rounded"
                    :class="getPriorityColor(request.priority)"
                  >
                    {{ request.priority.toUpperCase() }}
                  </span>
                </div>

                <p class="text-sm text-gray-600 mb-3">{{ request.description }}</p>

                <!-- Grid Info -->
                <div class="grid grid-cols-1 sm:grid-cols-4 gap-4">

                  <div>
                    <div class="text-xs text-gray-500">Request ID</div>
                    <div class="text-sm text-gray-900 mt-1 font-mono">
                      {{ request.id }}
                    </div>
                  </div>

                  <div>
                    <div class="text-xs text-gray-500">Requester</div>
                    <div class="text-sm text-gray-900 mt-1">
                      {{ request.requester }}
                    </div>
                    <div class="text-xs text-gray-500">{{ request.requesterRole }}</div>
                  </div>

                  <div>
                    <div class="text-xs text-gray-500">Date Submitted</div>
                    <div class="text-sm text-gray-900 mt-1">
                      {{ request.date }}
                    </div>
                  </div>

                  <div>
                    <div class="text-xs text-gray-500">Amount</div>
                    <div class="text-lg text-blue-600 mt-1">
                      {{ formatCurrency(request.amount) }}
                    </div>
                  </div>

                </div>

              </div>
            </div>

            <!-- RIGHT SIDE -->
            <div
              v-if="request.status === 'pending'"
              class="flex gap-2 ml-4"
            >
              <Button variant="danger" size="sm">
                <XCircle class="w-4 h-4 mr-2" />
                Reject
              </Button>

              <Button variant="success" size="sm">
                <CheckCircle class="w-4 h-4 mr-2" />
                Approve
              </Button>
            </div>

          </div>
        </CardContent>
      </Card>
    </div>

  </div>
</template>
