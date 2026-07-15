<script setup>
import { RouterLink } from 'vue-router'
import { useCredentialStore } from '@/stores/auth'
import { useEquipmentOwnerStore } from '@/stores/equipmentOwner'
import { onMounted, ref, computed, defineProps } from 'vue'

const props = defineProps(['searchQuery'])

const credential_store = useCredentialStore()
const equipment_owner_store = useEquipmentOwnerStore()

const equipmentOwners = ref([])

const pendingOwners = computed(() =>
  equipmentOwners.value.filter(owner =>
    owner.verification_status === 'Pending' &&
    (
      owner.name.toLowerCase().includes(props.searchQuery.toLowerCase()) ||
      owner.phone.toLowerCase().includes(props.searchQuery.toLowerCase())
    )
  )
)

const approvedOwners = computed(() =>
  equipmentOwners.value.filter(owner =>
    owner.verification_status === 'Approved' &&
    (
      owner.name.toLowerCase().includes(props.searchQuery.toLowerCase()) ||
      owner.phone.toLowerCase().includes(props.searchQuery.toLowerCase())
    )
  )
)

const rejectedOwners = computed(() =>
  equipmentOwners.value.filter(owner =>
    owner.verification_status === 'Rejected' &&
    (
      owner.name.toLowerCase().includes(props.searchQuery.toLowerCase()) ||
      owner.phone.toLowerCase().includes(props.searchQuery.toLowerCase())
    )
  )
)

onMounted(async () => {

  if (credential_store.getUserRole() === 'admin') {

    try {
      equipmentOwners.value = await equipment_owner_store.getEquipmentOwners()
    }
    catch (errorMessage) {
      console.error(errorMessage)
    }

  }

})
</script>

<template>

<div>

<div class="container-fluid">

<h4>Pending Equipment Owners</h4>

<table class="table table-striped">

<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Actions</th>
</tr>
</thead>

<tbody>

<tr
v-for="owner in pendingOwners"
:key="owner.id"
>

<td>{{ owner.name }}</td>
<td>{{ owner.description }}</td>

<td>

<RouterLink
:to="`/equipment_owners/${owner.id}`"
class="btn btn-primary btn-sm"
>
Edit
</RouterLink>

</td>

</tr>

</tbody>

</table>

<h4>Approved Equipment Owners</h4>

<table class="table table-striped">

<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Actions</th>
</tr>
</thead>

<tbody>

<tr
v-for="owner in approvedOwners"
:key="owner.id"
>

<td>{{ owner.name }}</td>
<td>{{ owner.description }}</td>

<td>

<RouterLink
:to="`/equipment_owners/${owner.id}`"
class="btn btn-primary btn-sm"
>
Edit
</RouterLink>

</td>

</tr>

</tbody>

</table>

<h4>Rejected Equipment Owners</h4>

<table class="table table-striped">

<thead>
<tr>
<th>Name</th>
<th>Description</th>
<th>Actions</th>
</tr>
</thead>

<tbody>

<tr
v-for="owner in rejectedOwners"
:key="owner.id"
>

<td>{{ owner.name }}</td>
<td>{{ owner.description }}</td>

<td>

<RouterLink
:to="`/equipment_owners/${owner.id}`"
class="btn btn-primary btn-sm"
>
Edit
</RouterLink>

</td>

</tr>

</tbody>

</table>

</div>

</div>

</template>