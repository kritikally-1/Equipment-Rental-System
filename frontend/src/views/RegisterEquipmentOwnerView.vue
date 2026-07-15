<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useEquipmentOwnerStore } from '@/stores/equipmentOwner'
import { useMessageStore } from '@/stores/message'

const router = useRouter()
const equipment_owner_store = useEquipmentOwnerStore()
const message_store = useMessageStore()

const name = ref('')
const phone = ref('')
const address = ref('')
const pincode = ref('')
const description = ref('')

async function registerEquipmentOwner() {

  if (!name.value || !phone.value || !address.value || !pincode.value) {
    message_store.updateErrorMessage("Please fill all required fields")
    return
  }

  try {

    await equipment_owner_store.createEquipmentOwner({
      name: name.value,
      phone: phone.value,
      address: address.value,
      pincode: pincode.value,
      description: description.value
    })

    message_store.updateErrorMessage(
      "Equipment Owner profile created. Waiting for admin approval."
    )

    router.push('/')

  } catch (err) {

    message_store.updateErrorMessage(err.message)

  }

}
</script>

<template>

<div class="container mt-4">

<h2>Register Equipment Owner</h2>

<form @submit.prevent="registerEquipmentOwner">

<div class="mb-3">
<label>Name</label>
<input class="form-control" v-model="name">
</div>

<div class="mb-3">
<label>Phone</label>
<input class="form-control" v-model="phone">
</div>

<div class="mb-3">
<label>Address</label>
<input class="form-control" v-model="address">
</div>

<div class="mb-3">
<label>Pincode</label>
<input class="form-control" v-model="pincode">
</div>

<div class="mb-3">
<label>Description</label>
<textarea class="form-control" v-model="description"></textarea>
</div>

<button class="btn btn-primary">
Submit
</button>

</form>

</div>

</template>