<script setup>
import { RouterLink, useRoute } from 'vue-router'
import { useCredentialStore } from '@/stores/auth'
import { useRentalRequestStore } from '@/stores/rentalRequest'
import { onMounted, ref, computed } from 'vue'

const credential_store = useCredentialStore()
const rental_request_store = useRentalRequestStore()

const rentalRequests = ref([])

const userRole = computed(() => credential_store.getUserRole())
const route = useRoute()
const isHistoryPage = computed(() => route.path === '/rental_requests/history')

async function exportCSV() {

  await fetch("http://127.0.0.1:5000/api/export/rental_requests", {
    method: "GET",
    headers: {
      "Authentication-Token": credential_store.getAuthToken()
    }
  })

  alert("CSV export started. You will receive an email when ready.")
}

onMounted(async () => {

  try {
    rentalRequests.value = await rental_request_store.getRentalRequests()
  }
  catch (errorMessage) {
    console.error(errorMessage)
  }

})
</script>

<template>

  <!-- Equipment Owner/Admin -->

  <div v-if="userRole === 'equipment_owner' || userRole === 'admin'">

    <div class="container-fluid">

      <table class="table table-striped">

        <thead>
          <tr>
            <th>Customer</th>
            <th>Equipment</th>
            <th>Status</th>
            <th>Actions</th>
          </tr>
        </thead>

        <tbody>

          <tr
            v-for="rentalRequest in rentalRequests"
            :key="rentalRequest.id"
          >

            <td>{{ rentalRequest.customer.name }}</td>
            <td>{{ rentalRequest.equipment.name }}</td>
            <td>{{ rentalRequest.rental_status }}</td>

            <td>

              <RouterLink
                :to="`/rental_requests/${rentalRequest.id}`"
                class="btn btn-primary btn-sm"
              >
                View
              </RouterLink>

            </td>

          </tr>

        </tbody>

      </table>

    </div>

  </div>

  <!-- Customer -->

  <div v-else-if="userRole === 'customer'">

    <div class="container-fluid">

      <button
        class="btn btn-success mb-3"
        @click="exportCSV"
      >
        Export Rental Requests CSV
      </button>

      <table class="table table-striped">

        <thead>

          <tr>
            <th>S. No.</th>
            <th>Equipment</th>
            <th>Equipment Owner</th>
            <th>Request Date</th>
            <th>Status</th>
            <th v-if="!isHistoryPage">Actions</th>
          </tr>

        </thead>

        <tbody>

          <tr
            v-for="(rentalRequest, index) in rentalRequests"
            :key="rentalRequest.id"
          >

            <td>{{ index + 1 }}</td>
            <td>{{ rentalRequest.equipment.name }}</td>
            <td>{{ rentalRequest.equipment.equipment_owner_name }}</td>
            <td>{{ rentalRequest.request_date }}</td>
            <td>{{ rentalRequest.rental_status }}</td>

            <td v-if="!isHistoryPage">

              <RouterLink
                :to="`/rental_requests/${rentalRequest.id}`"
                class="btn btn-primary btn-sm"
              >
                View
              </RouterLink>

            </td>

          </tr>

        </tbody>

      </table>

    </div>

  </div>

</template>