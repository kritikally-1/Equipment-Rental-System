<script setup>
import { RouterLink } from 'vue-router'
import { useCredentialStore } from '@/stores/auth'
import { useEquipmentStore } from '@/stores/equipment'
import { onMounted, ref, computed, defineProps } from 'vue'
import { useRentalRequestStore } from '@/stores/rentalRequest'

const credential_store = useCredentialStore();
const rental_request_store = useRentalRequestStore()
const equipment_store = useEquipmentStore();

const equipments = ref([]);
const rentalRequests = ref([]);

const props = defineProps(['searchQuery'])

onMounted(async () => {

    if (
        credential_store.getUserRole() === 'admin' ||
        credential_store.getUserRole() === 'customer'
    ) {
        try {
            equipments.value = await equipment_store.getEquipments();
        } catch (errorMessage) {
            console.error(errorMessage);
        }
    }

    if (credential_store.getUserRole() === 'equipment_owner') {
        try {
            equipments.value = await equipment_store.getEquipmentByOwner();
        } catch (errorMessage) {
            console.error(errorMessage);
        }
    }

    rentalRequests.value = await rental_request_store.getRentalRequests()

});

const requestedEquipment = computed(() =>
    equipments.value.filter(e =>
        rentalRequests.value.some(r => r.equipment.id === e.id)
    )
)

const availableEquipment = computed(() =>
    filteredEquipment.value.filter(e =>
        !rentalRequests.value.some(r => r.equipment.id === e.id)
    )
)

function getRentalRequestsByStatus(equipmentId, status) {

    return rentalRequests.value.filter(
        req =>
            req.equipment.id === equipmentId &&
            req.rental_status === status
    )

}

const filteredEquipment = computed(() => {

    const query = (props.searchQuery || '').toLowerCase()

    return equipments.value.filter(e =>
        (e.name || '').toLowerCase().includes(query) ||
        (e.equipment_owner_name || '').toLowerCase().includes(query) ||
        (e.category || '').toLowerCase().includes(query)
    )

})
</script>

<template>

<div
class="container"
v-if="credential_store.getUserRole() === 'equipment_owner'"
>

<div
v-for="equipment in filteredEquipment"
:key="equipment.id"
class="card mb-4"
>

<div class="card-body">

<h4>{{ equipment.name }}</h4>

<p><strong>Category:</strong> {{ equipment.category }}</p>
<p><strong>Price/Day:</strong> ₹{{ equipment.price_per_day }}</p>
<p><strong>Availability:</strong> {{ equipment.availability_status ? "Available" : "Unavailable" }}</p>

<RouterLink
:to="`/equipment/${equipment.id}`"
class="btn btn-primary btn-sm"
>
Edit
</RouterLink>

<hr>

<h5>Rental Requests</h5>

<hr>

<h5>Requested</h5>

<table class="table table-sm table-warning">

<thead>
<tr>
<th>Customer</th>
<th>Phone</th>
<th>Status</th>
<th>View</th>
</tr>
</thead>

<tbody>

<tr
v-for="rentalRequest in getRentalRequestsByStatus(equipment.id,'Requested')"
:key="rentalRequest.id"
>

<td>{{ rentalRequest.customer.name }}</td>
<td>{{ rentalRequest.customer.phone }}</td>
<td>{{ rentalRequest.rental_status }}</td>

<td>

<RouterLink
:to="`/rental_requests/${rentalRequest.id}`"
class="btn btn-sm btn-secondary"
>
View
</RouterLink>

</td>

</tr>

</tbody>

</table>

<h5>Accepted</h5>

<table class="table table-sm table-primary">

<thead>
<tr>
<th>Customer</th>
<th>Phone</th>
<th>Status</th>
<th>View</th>
</tr>
</thead>

<tbody>

<tr
v-for="rentalRequest in getRentalRequestsByStatus(equipment.id,'Accepted')"
:key="rentalRequest.id"
>

<td>{{ rentalRequest.customer.name }}</td>
<td>{{ rentalRequest.customer.phone }}</td>
<td>{{ rentalRequest.rental_status }}</td>

<td>

<RouterLink
:to="`/rental_requests/${rentalRequest.id}`"
class="btn btn-sm btn-secondary"
>
View
</RouterLink>

</td>

</tr>

</tbody>

</table>

<h5>Rejected</h5>

<table class="table table-sm table-danger">

<thead>
<tr>
<th>Customer</th>
<th>Phone</th>
<th>Status</th>
<th>View</th>
</tr>
</thead>

<tbody>

<tr
v-for="rentalRequest in getRentalRequestsByStatus(equipment.id,'Rejected')"
:key="rentalRequest.id"
>

<td>{{ rentalRequest.customer.name }}</td>
<td>{{ rentalRequest.customer.phone }}</td>
<td>{{ rentalRequest.rental_status }}</td>

<td>

<RouterLink
:to="`/rental_requests/${rentalRequest.id}`"
class="btn btn-sm btn-secondary"
>
View
</RouterLink>

</td>

</tr>

</tbody>

</table>

<h5>Returned</h5>

<table class="table table-sm table-success">

<thead>
<tr>
<th>Customer</th>
<th>Phone</th>
<th>Status</th>
<th>View</th>
</tr>
</thead>

<tbody>

<tr
v-for="rentalRequest in getRentalRequestsByStatus(equipment.id,'Returned')"
:key="rentalRequest.id"
>

<td>{{ rentalRequest.customer.name }}</td>
<td>{{ rentalRequest.customer.phone }}</td>
<td>{{ rentalRequest.rental_status }}</td>

<td>

<RouterLink
:to="`/rental_requests/${rentalRequest.id}`"
class="btn btn-sm btn-secondary"
>
View
</RouterLink>

</td>

</tr>

</tbody>

</table>

</div>

</div>

</div>

<!-- Admin -->

<div v-else-if="credential_store.getUserRole() === 'admin'">

<div class="container-fluid">

<table class="table table-striped">

<thead>
<tr>
<th>Equipment</th>
<th>Description</th>
<th>Equipment Owner</th>
<th>Actions</th>
</tr>
</thead>

<tbody>

<tr
v-for="equipment in filteredEquipment"
:key="equipment.id"
>

<td>{{ equipment.name }}</td>
<td>{{ equipment.description }}</td>
<td>{{ equipment.equipment_owner_name }}</td>

<td>

<RouterLink
:to="`/equipment/${equipment.id}`"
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

<!-- Customer -->

<div v-else-if="credential_store.getUserRole() === 'customer'">

<div>

<h3>Available Equipment</h3>

<div class="container-fluid">

<table class="table table-striped">

<thead>

<tr>
<th>Name</th>
<th>Category</th>
<th>Equipment Owner</th>
<th>Actions</th>
</tr>

</thead>

<tbody>

<tr
v-for="equipment in availableEquipment"
:key="equipment.id"
>

<td>{{ equipment.name }}</td>
<td>{{ equipment.category }}</td>
<td>{{ equipment.equipment_owner_name }}</td>

<td>

<RouterLink
:to="`/equipment/${equipment.id}`"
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

</div>

<!--

<div>

<h3>Requested Equipment</h3>

<div class="container-fluid">

<table class="table table-striped">

<thead>

<tr>
<th>Name</th>
<th>Category</th>
<th>Equipment Owner</th>
<th>Actions</th>
</tr>

</thead>

<tbody>

<tr
v-for="equipment in requestedEquipment"
:key="equipment.id"
>

<td>{{ equipment.name }}</td>
<td>{{ equipment.category }}</td>
<td>{{ equipment.equipment_owner_name }}</td>

<td>

<RouterLink
:to="`/equipment/${equipment.id}`"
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

-->

</template>