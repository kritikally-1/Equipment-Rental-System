<script setup>
import Equipment from '@/components/Equipment.vue'
import EquipmentOwners from '@/components/EquipmentOwners.vue'
import Customers from '@/components/Customers.vue'
import RentalRequests from '@/components/RentalRequests.vue'

import { RouterLink } from 'vue-router'
import { computed, ref, onMounted, defineProps } from 'vue'
import { useCredentialStore } from '@/stores/auth'
import { useStatsStore } from '@/stores/stats'
import { useEquipmentOwnerStore } from '@/stores/equipmentOwner'
import { useCustomerStore } from '@/stores/customer'
import { useRouter } from 'vue-router'

const props = defineProps(['searchQuery'])

const credential_store = useCredentialStore()
const equipment_owner_store = useEquipmentOwnerStore()
const customer_store = useCustomerStore()

const router = useRouter()

const userRole = computed(() => credential_store.getUserRole())

const stats_store = useStatsStore()

const waitingApproval = ref(false)

const stats = ref({})

onMounted(async () => {

    if (credential_store.getUserRole() === 'admin') {
        stats.value = await stats_store.getAdminStats()
    }

    if (credential_store.getUserRole() === 'equipment_owner') {

        const result = await equipment_owner_store.getMyEquipmentOwner()

        if (!result.exists) {
            router.push('/equipment_owner/register')
            return
        }

        if (result.equipment_owner.verification_status !== "Approved") {
            waitingApproval.value = true
            return
        }

    }

    if (credential_store.getUserRole() === 'customer') {

        const result = await customer_store.getMyCustomer()

        if (!result.exists) {
            router.push('/customer/register')
            return
        }

    }

})
</script>

<template>

<div class="container center-fluid" v-if="!credential_store.isAuthenticated">

    <h1>Please login to access the dashboard.</h1>

    <RouterLink to="/login" class="btn btn-success me-2">
        Login
    </RouterLink>

    <RouterLink to="/register" class="btn btn-warning text-dark">
        Register
    </RouterLink>

</div>

<div class="container center-fluid" v-else>

    <!-- ================= ADMIN ================= -->

    <div v-if="userRole === 'admin'">

        <h1>Admin Dashboard</h1>

        <h3>Dashboard Stats</h3>

        <div class="row mb-4 text-center">

            <div class="col">
                <div class="card p-3">
                    <h5>Equipment Owners</h5>
                    <h3>{{ stats.total_equipment_owners }}</h3>
                </div>
            </div>

            <div class="col">
                <div class="card p-3">
                    <h5>Customers</h5>
                    <h3>{{ stats.total_customers }}</h3>
                </div>
            </div>

            <div class="col">
                <div class="card p-3">
                    <h5>Equipment</h5>
                    <h3>{{ stats.total_equipment }}</h3>
                </div>
            </div>

            <div class="col">
                <div class="card p-3">
                    <h5>Rental Requests</h5>
                    <h3>{{ stats.total_rental_requests }}</h3>
                </div>
            </div>

        </div>

        <div>
            <h3>Equipment Owners</h3>
            <EquipmentOwners :searchQuery="props.searchQuery" />
        </div>

        <div>
            <h3>Customers</h3>
            <Customers :searchQuery="props.searchQuery" />
        </div>

        <div>
            <h3>Equipment</h3>
            <Equipment />
        </div>

        <div>
            <h3>Rental Requests</h3>
            <RentalRequests />
        </div>

    </div>

    <!-- ================= EQUIPMENT OWNER ================= -->

    <div v-else-if="userRole === 'equipment_owner'">

        <h1>Equipment Owner Dashboard</h1>

        <div v-if="waitingApproval">

            <h3>Your profile is pending admin approval.</h3>

            <p>
                Please wait until the administrator verifies your profile.
            </p>

            <button
                class="btn btn-danger mb-3"
                @click="credential_store.clearCredential(); router.push('/login')"
            >
                Logout
            </button>

        </div>

        <div v-else>

            <RouterLink
                to="/equipment/create"
                class="btn btn-success mb-3"
            >
                Add Equipment
            </RouterLink>

            <div>

                <h3>My Equipment</h3>

                <Equipment />

            </div>

        </div>

    </div>

    <!-- ================= CUSTOMER ================= -->

    <div v-else-if="userRole === 'customer'">

        <h1>Customer Dashboard</h1>

        <div>

            <h3>Available Equipment</h3>

            <Equipment />

        </div>

        <div>

            <h3>Rental Requests</h3>

            <RentalRequests />

        </div>

    </div>

</div>

</template>