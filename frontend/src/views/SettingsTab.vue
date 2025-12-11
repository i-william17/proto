<script setup lang="ts">
import Card from '../components/ui/Card.vue';
import CardHeader from '../components/ui/Card.vue';
import CardContent from '../components/ui/Card.vue';
import Button from '../components/ui/Button.vue';
import Badge from '../components/ui/StatBadge.vue';

import {
  User,
  Bell,
  Shield,
  Database,
  Download,
  Mail
} from 'lucide-vue-next';

const notificationItems = [
  { label: 'Email notifications for new approvals', checked: true },
  { label: 'Daily summary reports', checked: true },
  { label: 'VAT compliance reminders', checked: true },
  { label: 'Escrow release alerts', checked: false },
  { label: 'Weekly financial reports', checked: true },
];
</script>

<template>
  <div class="space-y-6">

    <!-- ====================== -->
    <!-- PROFILE SETTINGS -->
    <!-- ====================== -->
    <Card>
      <CardHeader>
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 bg-blue-100 rounded-lg flex items-center justify-center">
            <User class="w-5 h-5 text-blue-600" />
          </div>
          <div>
            <h3 class="text-lg text-gray-900">Profile Settings</h3>
            <p class="text-sm text-gray-500 mt-1">Manage your account information</p>
          </div>
        </div>
      </CardHeader>

      <CardContent>
        <div class="space-y-4">

          <div class="grid grid-cols-1 sm:grid-cols-2 gap-4">
            <div>
              <label class="block text-sm text-gray-700 mb-2">Full Name</label>
              <input
                type="text"
                value="Sarah Wanjiku"
                class="w-full px-4 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>

            <div>
              <label class="block text-sm text-gray-700 mb-2">Email Address</label>
              <input
                type="email"
                value="sarah.wanjiku@financehub.co.ke"
                class="w-full px-4 py-2 border border-gray-300 rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
              />
            </div>
          </div>

          <div>
            <label class="block text-sm text-gray-700 mb-2">Role</label>
            <input
              type="text"
              value="Senior Accountant"
              disabled
              class="w-full px-4 py-2 border border-gray-300 rounded-md bg-gray-50 text-gray-500"
            />
          </div>

          <div class="pt-4 flex gap-2">
            <Button variant="primary">Save Changes</Button>
            <Button variant="outline">Cancel</Button>
          </div>

        </div>
      </CardContent>
    </Card>

    <!-- ====================== -->
    <!-- NOTIFICATION SETTINGS -->
    <!-- ====================== -->
    <Card>
      <CardHeader>
        <div class="flex items-center gap-3">
          <div class="w-10 h-10 bg-purple-100 rounded-lg flex items-center justify-center">
            <Bell class="w-5 h-5 text-purple-600" />
          </div>
          <div>
            <h3 class="text-lg text-gray-900">Notification Preferences</h3>
            <p class="text-sm text-gray-500 mt-1">Choose what notifications you receive</p>
          </div>
        </div>
      </CardHeader>

      <CardContent>
        <div class="space-y-4">
          <label
            v-for="(item, index) in notificationItems"
            :key="index"
            class="flex items-center gap-3 p-3 hover:bg-gray-50 rounded-lg cursor-pointer"
          >
            <input
              type="checkbox"
              :checked="item.checked"
              class="w-5 h-5 text-blue-500 rounded focus:ring-2 focus:ring-blue-500"
            />
            <span class="text-sm text-gray-900">{{ item.label }}</span>
          </label>
        </div>
      </CardContent>
    </Card>

    <!-- ====================== -->
    <!-- SECURITY + DATA EXPORT -->
    <!-- ====================== -->
    <div class="grid grid-cols-1 sm:grid-cols-2 gap-6">

      <!-- Security -->
      <Card>
        <CardHeader>
          <div class="flex items-center gap-3">
            <div class="w-10 h-10 bg-red-100 rounded-lg flex items-center justify-center">
              <Shield class="w-5 h-5 text-red-600" />
            </div>
            <div>
              <h3 class="text-lg text-gray-900">Security</h3>
              <p class="text-sm text-gray-500 mt-1">Manage security settings</p>
            </div>
          </div>
        </CardHeader>

        <CardContent>
          <div class="space-y-3">
            <Button variant="outline" class="w-full justify-start">
              Change Password
            </Button>
            <Button variant="outline" class="w-full justify-start">
              Enable Two-Factor Auth
            </Button>
            <Button variant="outline" class="w-full justify-start">
              View Login History
            </Button>
          </div>
        </CardContent>
      </Card>

      <!-- Data Export -->
      <Card>
        <CardHeader>
          <div class="flex items-center gap-3">
            <div class="w-10 h-10 bg-green-100 rounded-lg flex items-center justify-center">
              <Database class="w-5 h-5 text-green-600" />
            </div>
            <div>
              <h3 class="text-lg text-gray-900">Data & Export</h3>
              <p class="text-sm text-gray-500 mt-1">Download your data</p>
            </div>
          </div>
        </CardHeader>

        <CardContent>
          <div class="space-y-3">
            <Button variant="outline" class="w-full justify-start">
              <Download class="w-4 h-4 mr-2" />
              Export All Transactions
            </Button>

            <Button variant="outline" class="w-full justify-start">
              <Download class="w-4 h-4 mr-2" />
              Export VAT Reports
            </Button>

            <Button variant="outline" class="w-full justify-start">
              <Download class="w-4 h-4 mr-2" />
              Export Audit Trail
            </Button>
          </div>
        </CardContent>
      </Card>

    </div>

    <!-- ====================== -->
    <!-- SYSTEM INFO -->
    <!-- ====================== -->
    <Card>
      <CardHeader>
        <h3 class="text-lg text-gray-900">System Information</h3>
      </CardHeader>

      <CardContent>
        <div class="grid grid-cols-1 sm:grid-cols-3 gap-6">

          <div>
            <div class="text-sm text-gray-600">Version</div>
            <div class="text-lg text-gray-900 mt-1">2.4.1</div>
          </div>

          <div>
            <div class="text-sm text-gray-600">Last Updated</div>
            <div class="text-lg text-gray-900 mt-1">Nov 20, 2025</div>
          </div>

          <div>
            <div class="text-sm text-gray-600">Support</div>
            <div class="text-lg text-blue-600 mt-1 flex items-center gap-2">
              <Mail class="w-5 h-5" />
              <span>support@financehub.com</span>
            </div>
          </div>

        </div>
      </CardContent>
    </Card>

  </div>
</template>
