<script setup>
import { useRoute } from 'vue-router'
import { ref, onMounted, computed } from 'vue'
import { useRentalRequestStore } from '@/stores/rentalRequest'
import { useCredentialStore } from '@/stores/auth'

const route = useRoute()

const credential_store = useCredentialStore()
const rental_request_store = useRentalRequestStore()

const rentalRequest = ref()
const return_date = ref('')

const userRole = computed(() => credential_store.getUserRole())

onMounted(async () => {
  rentalRequest.value = await rental_request_store.getRentalRequestById(route.params.id)
})

async function updateStatus(status) {

  await fetch(`http://127.0.0.1:5000/api/rental_requests/${rentalRequest.value.id}`, {
    method: 'PUT',
    headers: {
      'Content-Type': 'application/json',
      'Authentication-Token': credential_store.getAuthToken(),
    },
    body: JSON.stringify({
      rental_status: status,
      return_date: return_date.value
    })
  })

  rentalRequest.value = await rental_request_store.getRentalRequestById(route.params.id)
}
</script>

<template>

<div class="container mt-4" v-if="rentalRequest">

<div class="card shadow">

<div class="card-header bg-dark text-white">
<h4>Rental Request Details</h4>
</div>

<div class="card-body">

<h5 class="card-title">Customer Information</h5>

<p><strong>Name:</strong> {{ rentalRequest.customer.name }}</p>
<p><strong>Phone:</strong> {{ rentalRequest.customer.phone }}</p>
<p><strong>Address:</strong> {{ rentalRequest.customer.address }}</p>

<hr>

<h5 class="card-title">Equipment Information</h5>

<p><strong>Name:</strong> {{ rentalRequest.equipment.name }}</p>
<p><strong>Category:</strong> {{ rentalRequest.equipment.category }}</p>
<p><strong>Price Per Day:</strong> ₹{{ rentalRequest.equipment.price_per_day }}</p>
<p><strong>Status:</strong> {{ rentalRequest.rental_status }}</p>

</div>

<div class="card-footer">

<div v-if="userRole === 'equipment_owner'" class="mb-3">

<div class="mb-2">
<label>Return Date</label>
<input
type="date"
v-model="return_date"
class="form-control">
</div>

<button
class="btn btn-primary btn-sm me-2"
@click="updateStatus('Accepted')">
Accept
</button>

<button
class="btn btn-danger btn-sm me-2"
@click="updateStatus('Rejected')">
Reject
</button>

<button
class="btn btn-warning btn-sm me-2"
@click="updateStatus('Picked Up')">
Picked Up
</button>

<button
class="btn btn-info btn-sm me-2"
@click="updateStatus('Returned')">
Returned
</button>

<button
class="btn btn-success btn-sm"
@click="updateStatus('Closed')">
Close Request
</button>

</div>

<RouterLink
to="/"
class="btn btn-secondary btn-sm">
Back to Dashboard
</RouterLink>

</div>

</div>

</div>

</template>