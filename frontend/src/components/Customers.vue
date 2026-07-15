<script setup>
import { RouterLink } from 'vue-router'
import { useCredentialStore } from '@/stores/auth'
import { useCustomerStore } from '@/stores/customer'
import { onMounted, ref, defineProps, computed } from 'vue'

const props = defineProps(['searchQuery'])

const credential_store = useCredentialStore()
const customer_store = useCustomerStore()

const customers = ref([])

onMounted(async () => {

  if (credential_store.getUserRole() === 'admin') {

    try {
      customers.value = await customer_store.getCustomers()
    }
    catch (errorMessage) {
      console.error(errorMessage)
    }

  }

})

const filteredCustomers = computed(() =>
  customers.value.filter(customer =>
    customer.name.toLowerCase().includes(props.searchQuery.toLowerCase()) ||
    customer.phone.toLowerCase().includes(props.searchQuery.toLowerCase()) ||
    customer.pincode.toLowerCase().includes(props.searchQuery.toLowerCase())
  )
)
</script>

<template>

<div>

<div class="container-fluid">

<table class="table table-striped">

<thead>

<tr>
<th>Name</th>
<th>Phone</th>
<th>Actions</th>
</tr>

</thead>

<tbody>

<tr
v-for="customer in filteredCustomers"
:key="customer.id"
>

<td>{{ customer.name }}</td>

<td>{{ customer.phone }}</td>

<td>

<RouterLink
:to="`/customers/${customer.id}`"
class="btn btn-primary btn-sm"
>
View/Edit
</RouterLink>

</td>

</tr>

</tbody>

</table>

</div>

</div>

</template>