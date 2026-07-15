<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useCustomerStore } from '@/stores/customer'
import { useMessageStore } from '@/stores/message'

const router = useRouter()
const customer_store = useCustomerStore()
const message_store = useMessageStore()

const customerId = ref(null)
const isEdit = ref(false)

const name = ref('')
const phone = ref('')
const address = ref('')
const pincode = ref('')

onMounted(async () => {

  try {

    const data = await customer_store.getMyCustomer()

    customerId.value = data.customer.id
    name.value = data.customer.name
    phone.value = data.customer.phone
    address.value = data.customer.address
    pincode.value = data.customer.pincode

    isEdit.value = true

  } catch {

    isEdit.value = false

  }

})

async function submitProfile() {

  if (!name.value || !phone.value) {
    message_store.updateErrorMessage("Name and Phone are required")
    return
  }

  const formData = new FormData()

  formData.append("name", name.value)
  formData.append("phone", phone.value)
  formData.append("address", address.value)
  formData.append("pincode", pincode.value)

  try {

    if (isEdit.value) {

      await customer_store.updateCustomer(customerId.value, formData)

      message_store.updateErrorMessage("Profile updated successfully")

    } else {

      await customer_store.createCustomer(formData)

      message_store.updateErrorMessage("Customer profile created successfully")

    }

    router.push('/')

  } catch (err) {

    message_store.updateErrorMessage(err.message)

  }

}
</script>

<template>

<div class="container mt-4">

<h2>{{ isEdit ? "Update Customer Profile" : "Register Customer Profile" }}</h2>

<form @submit.prevent="submitProfile">

<div class="mb-3">
<label class="form-label">Name</label>
<input class="form-control" v-model="name">
</div>

<div class="mb-3">
<label class="form-label">Phone</label>
<input class="form-control" v-model="phone">
</div>

<div class="mb-3">
<label class="form-label">Address</label>
<textarea class="form-control" v-model="address"></textarea>
</div>

<div class="mb-3">
<label class="form-label">Pincode</label>
<input class="form-control" v-model="pincode">
</div>

<button class="btn btn-primary">
{{ isEdit ? "Update Profile" : "Create Customer Profile" }}
</button>

</form>

</div>

</template>