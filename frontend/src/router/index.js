import { createRouter, createWebHistory } from 'vue-router'

import HomeView from '../views/HomeView.vue'
import LoginView from '../views/LoginView.vue'
import RegisterView from '../views/RegisterView.vue'

import RentalRequestDetails from '@/components/RentalRequestDetails.vue'
import EquipmentDetails from '@/components/EquipmentDetails.vue'
import EquipmentOwnerDetails from '@/components/EquipmentOwnerDetails.vue'
import CustomerDetails from '@/components/CustomerDetails.vue'

import RegisterEquipmentOwnerView from '@/views/RegisterEquipmentOwnerView.vue'
import CreateEquipmentView from '@/views/CreateEquipmentView.vue'
import RegisterCustomerView from '@/views/RegisterCustomerView.vue'

import RentalRequests from '@/components/RentalRequests.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),

  routes: [
    {
      path: '/',
      name: 'home',
      component: HomeView,
    },
    {
      path: '/login',
      name: 'Login',
      component: LoginView,
    },
    {
      path: '/register',
      name: 'Register',
      component: RegisterView,
    },
    {
      path: '/rental_requests/:id',
      name: 'RentalRequestDetails',
      component: RentalRequestDetails,
    },
    {
      path: '/equipment/:id',
      name: 'EquipmentDetails',
      component: EquipmentDetails,
    },
    {
      path: '/equipment_owners/:id',
      name: 'EquipmentOwnerDetails',
      component: EquipmentOwnerDetails,
    },
    {
      path: '/customers/:id',
      name: 'CustomerDetails',
      component: CustomerDetails,
    },
    {
      path: '/equipment_owner/register',
      name: 'EquipmentOwnerRegister',
      component: RegisterEquipmentOwnerView,
    },
    {
      path: '/equipment/create',
      name: 'CreateEquipment',
      component: CreateEquipmentView,
    },
    {
      path: '/customer/register',
      name: 'CustomerRegister',
      component: RegisterCustomerView,
    },
    {
      path: '/rental_requests/history',
      name: 'RentalRequestHistory',
      component: RentalRequests,
    },
  ],
})

export default router