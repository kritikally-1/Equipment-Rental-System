<script setup>
import { useRoute, useRouter } from 'vue-router'
import { ref, onMounted, computed } from 'vue'
import { useEquipmentOwnerStore } from '@/stores/equipmentOwner'
import { useCredentialStore } from '@/stores/auth'

const route = useRoute()
const router = useRouter()

const credential_store = useCredentialStore()
const equipment_owner_store = useEquipmentOwnerStore()

const equipmentOwner = ref()

const userRole = computed(() => credential_store.getUserRole())

onMounted(async () => {
  equipmentOwner.value = await equipment_owner_store.getEquipmentOwnerById(route.params.id)
})

async function approveEquipmentOwner() {

  await equipment_owner_store.updateEquipmentOwner(equipmentOwner.value.id, {
    verification_status: 'Approved'
  })

  equipmentOwner.value = await equipment_owner_store.getEquipmentOwnerById(route.params.id)

  router.push('/')
}

async function rejectEquipmentOwner() {

  await equipment_owner_store.updateEquipmentOwner(equipmentOwner.value.id, {
    verification_status: 'Rejected'
  })

  router.push('/')
}

async function toggleEquipmentOwnerStatus() {

  const newStatus = !equipmentOwner.value.active_status

  await equipment_owner_store.updateEquipmentOwner(equipmentOwner.value.id, {
    active_status: newStatus
  })

  equipmentOwner.value = await equipment_owner_store.getEquipmentOwnerById(route.params.id)
}

async function deleteEquipmentOwner() {

  if (!confirm("Are you sure you want to delete this Equipment Owner?")) return

  await equipment_owner_store.deleteEquipmentOwner(equipmentOwner.value.id)

  router.push('/')
}
</script>

<template>

<div
v-if="equipmentOwner"
class="container center-fluid"
>

<div>

<h3>Equipment Owner Details</h3>

<p><strong>Name:</strong> {{ equipmentOwner.name }}</p>
<p><strong>Phone:</strong> {{ equipmentOwner.phone }}</p>
<p><strong>Address:</strong> {{ equipmentOwner.address }}</p>
<p><strong>Pincode:</strong> {{ equipmentOwner.pincode }}</p>
<p><strong>Description:</strong> {{ equipmentOwner.description }}</p>
<p><strong>Verification Status:</strong> {{ equipmentOwner.verification_status }}</p>
<p><strong>Blocked:</strong> {{ equipmentOwner.active_status ? "No" : "Yes" }}</p>

</div>

<div v-if="userRole === 'admin'">

<button
v-if="equipmentOwner.verification_status === 'Pending'"
class="btn btn-success btn-sm me-2"
@click="approveEquipmentOwner"
>
Approve
</button>

<button
v-if="equipmentOwner.verification_status === 'Pending'"
class="btn btn-warning btn-sm me-2"
@click="rejectEquipmentOwner"
>
Reject
</button>

<button
v-if="equipmentOwner.active_status"
class="btn btn-danger btn-sm"
@click="toggleEquipmentOwnerStatus"
>
Block Equipment Owner
</button>

<button
v-if="!equipmentOwner.active_status"
class="btn btn-success btn-sm"
@click="toggleEquipmentOwnerStatus"
>
Unblock Equipment Owner
</button>

<button
class="btn btn-danger btn-sm ms-2"
@click="deleteEquipmentOwner"
>
Delete Equipment Owner
</button>

</div>

<RouterLink
to="/"
class="btn btn-primary btn-sm"
>
Dashboard
</RouterLink>

</div>

</template>