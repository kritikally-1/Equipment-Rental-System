<script setup>
import { useRoute } from 'vue-router'
import { ref, onMounted, computed } from 'vue'
import { useCustomerStore } from '@/stores/customer'
import { useCredentialStore } from '@/stores/auth'

const route = useRoute()

const credential_store = useCredentialStore()
const customer_store = useCustomerStore()

const customer = ref()

const userRole = computed(() => credential_store.getUserRole())

onMounted(async () => {
  customer.value = await customer_store.getCustomerById(route.params.id)
})

async function toggleCustomerStatus() {

  const newStatus = !customer.value.active_status

  await customer_store.updateCustomer(customer.value.id, {
    active_status: newStatus
  })

  customer.value = await customer_store.getCustomerById(route.params.id)
}
</script>

<template>

<div v-if="customer">

<h3>Customer Details</h3>

<p><strong>Name:</strong> {{ customer.name }}</p>
<p><strong>Phone:</strong> {{ customer.phone }}</p>
<p><strong>Address:</strong> {{ customer.address }}</p>
<p><strong>Pincode:</strong> {{ customer.pincode }}</p>
<p><strong>Blocked:</strong> {{ customer.active_status ? "No" : "Yes" }}</p>

</div>

<div v-if="userRole === 'admin'">

<button
v-if="customer?.active_status"
class="btn btn-danger btn-sm"
@click="toggleCustomerStatus"
>
Block Customer
</button>

<button
v-if="!customer?.active_status"
class="btn btn-success btn-sm"
@click="toggleCustomerStatus"
>
Unblock Customer
</button>

</div>

<RouterLink
to="/"
class="btn btn-primary btn-sm"
>
Dashboard
</RouterLink>

</template>