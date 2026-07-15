import { defineStore } from "pinia";
import { useCredentialStore } from "./auth";

export const useEquipmentStore = defineStore('equipmentStore', () => {

    const credential_store = useCredentialStore();

    async function getEquipments() {

        const response = await fetch('http://127.0.0.1:5000/api/equipment', {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
                'Authentication-Token': credential_store.getAuthToken(),
            }
        });

        if (!response.ok) {
            throw new Error('Failed to fetch equipment');
        }

        return await response.json();
    }

    async function getEquipmentById(equipmentId) {

        const response = await fetch(`http://127.0.0.1:5000/api/equipment/${equipmentId}`, {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
                'Authentication-Token': credential_store.getAuthToken(),
            }
        });

        if (!response.ok) {
            throw new Error('Failed to fetch equipment');
        }

        return await response.json();
    }

    async function getEquipmentByOwner() {

        const response = await fetch('http://127.0.0.1:5000/api/equipment', {
            method: 'GET',
            headers: {
                'Content-Type': 'application/json',
                'Authentication-Token': credential_store.getAuthToken(),
            }
        });

        if (!response.ok) {
            throw new Error('Failed to fetch equipment');
        }

        return await response.json();
    }

    async function updateEquipment(equipmentId, payload) {

        const response = await fetch(`http://127.0.0.1:5000/api/equipment/${equipmentId}`, {
            method: 'PUT',
            headers: {
                'Content-Type': 'application/json',
                'Authentication-Token': credential_store.getAuthToken(),
            },
            body: JSON.stringify(payload)
        });

        if (!response.ok) {
            throw new Error('Failed to update equipment');
        }

        return await response.json();
    }

    async function deleteEquipment(equipmentId) {

        const response = await fetch(`http://127.0.0.1:5000/api/equipment/${equipmentId}`, {
            method: "DELETE",
            headers: {
                "Content-Type": "application/json",
                "Authentication-Token": credential_store.getAuthToken()
            }
        });

        if (!response.ok) {
            throw new Error("Failed to delete equipment");
        }

        return await response.json();
    }

    async function createEquipment(payload) {

        const response = await fetch('http://127.0.0.1:5000/api/equipment', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Authentication-Token': credential_store.getAuthToken(),
            },
            body: JSON.stringify(payload)
        });

        if (!response.ok) {
            throw new Error("Failed to create equipment");
        }

        return await response.json();
    }

    return {
        getEquipments,
        getEquipmentById,
        getEquipmentByOwner,
        updateEquipment,
        deleteEquipment,
        createEquipment
    }

});