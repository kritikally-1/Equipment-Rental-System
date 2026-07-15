import { defineStore } from "pinia";
import { useCredentialStore } from "./auth";

export const useRentalRequestStore = defineStore('rentalRequestStore', () => {

    async function getRentalRequests() {

        const credential_store = useCredentialStore();

        const response = await fetch(
            'http://127.0.0.1:5000/api/rental_requests',
            {
                method: 'GET',
                headers: {
                    'Content-Type': 'application/json',
                    'Authentication-Token': credential_store.getAuthToken(),
                }
            }
        );

        if (!response.ok) {
            throw new Error('Failed to fetch rental requests');
        }

        return await response.json();
    }

    async function getRentalRequestById(rentalRequestId) {

        const credential_store = useCredentialStore();

        const response = await fetch(
            `http://127.0.0.1:5000/api/rental_requests/${rentalRequestId}`,
            {
                method: 'GET',
                headers: {
                    'Content-Type': 'application/json',
                    'Authentication-Token': credential_store.getAuthToken(),
                }
            }
        );

        if (!response.ok) {
            throw new Error('Failed to fetch rental request');
        }

        return await response.json();
    }

    return {
        getRentalRequests,
        getRentalRequestById
    }

});