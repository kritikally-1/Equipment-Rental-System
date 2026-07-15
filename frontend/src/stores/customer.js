import { defineStore } from "pinia";
import { useCredentialStore } from "./auth";

export const useCustomerStore = defineStore('customerStore', () => {

    const credential_store = useCredentialStore();

    async function getCustomers() {

        const response = await fetch('http://127.0.0.1:5000/api/customers', {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
                'Authentication-Token': credential_store.getAuthToken(),
            }
        });

        if (!response.ok) {
            throw new Error('Failed to fetch customers');
        }

        return await response.json();
    }

    async function getCustomerById(customerId) {

        const response = await fetch(`http://127.0.0.1:5000/api/customers/${customerId}`, {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
                'Authentication-Token': credential_store.getAuthToken(),
            }
        });

        if (!response.ok) {
            throw new Error('Failed to fetch customer');
        }

        return await response.json();
    }

    async function updateCustomer(customerId, payload) {

        const response = await fetch(`http://127.0.0.1:5000/api/customers/${customerId}`, {
            method: 'PUT',
            headers: {
                'Authentication-Token': credential_store.getAuthToken(),
            },
            body: payload
        });

        if (!response.ok) {
            throw new Error('Failed to update customer');
        }

        return await response.json();
    }

    async function getMyCustomer() {

        const response = await fetch('http://127.0.0.1:5000/api/customer/me', {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
                'Authentication-Token': credential_store.getAuthToken(),
            }
        });

        if (!response.ok) {
            throw new Error('Failed to fetch customer profile');
        }

        return await response.json();
    }

    async function createCustomer(payload) {

        const response = await fetch('http://127.0.0.1:5000/api/customers', {
            method: 'POST',
            headers: {
                'Authentication-Token': credential_store.getAuthToken(),
            },
            body: payload
        });

        if (!response.ok) {
            throw new Error("Failed to create customer profile");
        }

        return await response.json();
    }

    return {
        getCustomers,
        getCustomerById,
        updateCustomer,
        getMyCustomer,
        createCustomer
    };

});