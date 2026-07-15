<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useEquipmentStore } from '@/stores/equipment'
import { useMessageStore } from '@/stores/message'

const router = useRouter()
const equipment_store = useEquipmentStore()
const message_store = useMessageStore()

const name = ref('')
const category = ref('')
const price_per_day = ref('')
const location = ref('')
const pincode = ref('')
const description = ref('')

async function createEquipment() {

    try {

        await equipment_store.createEquipment({
            name: name.value,
            category: category.value,
            price_per_day: price_per_day.value,
            location: location.value,
            pincode: pincode.value,
            description: description.value
        })

        message_store.updateErrorMessage("Equipment created successfully")

        router.push('/')

    } catch (err) {

        message_store.updateErrorMessage(err.message)

    }
}
</script>

<template>

<div class="container mt-4">

<h2>Add Equipment</h2>

<form @submit.prevent="createEquipment">

<div class="mb-3">
<label>Equipment Name</label>
<input class="form-control" v-model="name">
</div>

<div class="mb-3">
<label>Category</label>
<input class="form-control" v-model="category">
</div>

<div class="mb-3">
<label>Price Per Day</label>
<input type="number" class="form-control" v-model="price_per_day">
</div>

<div class="mb-3">
<label>Location</label>
<input class="form-control" v-model="location">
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
Add Equipment
</button>

</form>

</div>

</template>