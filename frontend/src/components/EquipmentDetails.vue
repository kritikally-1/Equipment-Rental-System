<script setup>
import { useRoute, useRouter } from 'vue-router'
import { ref, onMounted, computed } from 'vue'
import { useEquipmentStore } from '@/stores/equipment'
import { useCredentialStore } from '@/stores/auth'
import { useRentalRequestStore } from '@/stores/rentalRequest'
import { useMessageStore } from '@/stores/message'

const rental_request_store = useRentalRequestStore()
const message_store = useMessageStore()

const rentalRequests = ref([])

const route = useRoute()
const router = useRouter()

const credential_store = useCredentialStore()
const equipment_store = useEquipmentStore()

const equipment = ref()

const userRole = computed(() => credential_store.getUserRole())

const alreadyRequested = computed(() =>
  rentalRequests.value.some(
    request => request.equipment.id === equipment.value?.id
  )
)

onMounted(async () => {

  equipment.value = await equipment_store.getEquipmentById(route.params.id)

  if (userRole.value === 'customer') {
    rentalRequests.value = await rental_request_store.getRentalRequests()
  }

})

async function toggleAvailability() {

  await equipment_store.updateEquipment(equipment.value.id, {
    availability_status: !equipment.value.availability_status
  })

  equipment.value = await equipment_store.getEquipmentById(route.params.id)
}

async function deleteEquipment() {

  await equipment_store.deleteEquipment(equipment.value.id)

  router.push('/')

}

async function requestEquipment() {

  try {

    await fetch('http://127.0.0.1:5000/api/rental_requests', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authentication-Token': credential_store.getAuthToken()
      },
      body: JSON.stringify({
        equipment_id: equipment.value.id,
        start_date: new Date().toISOString().split('T')[0],
        end_date: new Date().toISOString().split('T')[0]
      })
    })

    message_store.updateErrorMessage("Rental request submitted successfully.")

    rentalRequests.value.push({
      equipment: {
        id: equipment.value.id
      }
    })

  }
  catch (err) {

    message_store.updateErrorMessage("Failed to create rental request.")

  }

}
</script>

<template>

<div v-if="equipment">

<h3>Equipment Details</h3>

<p><strong>Name:</strong> {{ equipment.name }}</p>
<p><strong>Category:</strong> {{ equipment.category }}</p>
<p><strong>Description:</strong> {{ equipment.description }}</p>
<p><strong>Price Per Day:</strong> ₹{{ equipment.price_per_day }}</p>
<p><strong>Location:</strong> {{ equipment.location }}</p>
<p><strong>Pincode:</strong> {{ equipment.pincode }}</p>
<p><strong>Equipment Owner:</strong> {{ equipment.equipment_owner_name }}</p>

<p
v-if="userRole === 'admin' || userRole === 'equipment_owner'"
>
<strong>Availability:</strong>
{{ equipment.availability_status ? 'Available' : 'Unavailable' }}
</p>

</div>

<div
v-if="userRole === 'admin' || userRole === 'equipment_owner'"
>

<button
v-if="equipment?.availability_status"
class="btn btn-warning btn-sm"
@click="toggleAvailability"
>
Mark Unavailable
</button>

<button
v-else
class="btn btn-success btn-sm"
@click="toggleAvailability"
>
Mark Available
</button>

<button
class="btn btn-danger btn-sm ms-2"
@click="deleteEquipment"
>
Delete Equipment
</button>

</div>

<div v-if="userRole === 'customer'">

<button
v-if="!alreadyRequested"
class="btn btn-success"
@click="requestEquipment"
>
Request Equipment
</button>

<button
v-else
class="btn btn-secondary"
disabled
>
Already Requested
</button>

</div>

<RouterLink
to="/"
class="btn btn-primary btn-sm"
>
Dashboard
</RouterLink>

</template>