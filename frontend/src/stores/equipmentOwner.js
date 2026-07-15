import { defineStore } from "pinia";
import { useCredentialStore } from "./auth";

export const useEquipmentOwnerStore = defineStore('equipmentOwnerStore', () => {

    const credential_store = useCredentialStore();

    async function getEquipmentOwners() {

        const response = await fetch('http://127.0.0.1:5000/api/equipment_owners', {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
                'Authentication-Token': credential_store.getAuthToken(),
            }
        });

        if (!response.ok) {
            throw new Error('Failed to fetch equipment owners');
        }

        return await response.json();
    }

    async function getEquipmentOwnerById(ownerId) {

        const response = await fetch(`http://127.0.0.1:5000/api/equipment_owners/${ownerId}`, {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
                'Authentication-Token': credential_store.getAuthToken(),
            }
        });

        if (!response.ok) {
            throw new Error('Failed to fetch equipment owner');
        }

        return await response.json();
    }

    async function updateEquipmentOwner(ownerId, payload) {

        const response = await fetch(`http://127.0.0.1:5000/api/equipment_owners/${ownerId}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json',
                'Authentication-Token': credential_store.getAuthToken(),
            },
            body: JSON.stringify(payload)
        });

        if (!response.ok) {
            throw new Error('Failed to update equipment owner');
        }

        return await response.json();
    }

    async function deleteEquipmentOwner(ownerId) {

        const response = await fetch(`http://127.0.0.1:5000/api/equipment_owners/${ownerId}`, {
            method: 'DELETE',
            headers: {
                'Content-Type': 'application/json',
                'Authentication-Token': credential_store.getAuthToken(),
            }
        });

        if (!response.ok) {
            throw new Error('Failed to delete equipment owner');
        }

        return await response.json();
    }

    async function createEquipmentOwner(payload) {

        const response = await fetch('http://127.0.0.1:5000/api/equipment_owners', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authentication-Token': credential_store.getAuthToken(),
            },
            body: JSON.stringify(payload)
        });

        if (!response.ok) {
            throw new Error('Failed to create equipment owner profile');
        }

        return await response.json();
    }

    async function getMyEquipmentOwner() {

        const response = await fetch('http://127.0.0.1:5000/api/equipment_owner/me', {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
                'Authentication-Token': credential_store.getAuthToken(),
            }
        });

        if (!response.ok) {
            throw new Error('Failed to fetch equipment owner profile');
        }

        return await response.json();
    }

    return {
        getEquipmentOwners,
        getEquipmentOwnerById,
        updateEquipmentOwner,
        deleteEquipmentOwner,
        createEquipmentOwner,
        getMyEquipmentOwner
    };

});