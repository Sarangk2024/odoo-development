/** @odoo-module **/

import { Interaction } from "@web/public/interaction";
import { registry } from "@web/core/registry";

export class WorkOrderFormInteraction extends Interaction {
    static selector = ".o_workshop_work_order_form";
    dynamicContent = {
        "select[name='customer_name']": {
            "t-on-change": () => this.filterVehicles(),
        },
        "select[name='job_type_name']": {
            "t-on-change": () => this.filterBays(),
        },
    };
    setup() {
        this.customerSelect = this.el.querySelector("[name='customer_name']");
        this.vehicleSelect = this.el.querySelector("[name='vehicle_name']");
        this.jobTypeSelect = this.el.querySelector("[name='job_type_name']");
        this.baySelect = this.el.querySelector("[name='bay_name']");
        this.vehicles = this.vehicleSelect
            ? [...this.vehicleSelect.querySelectorAll("option[value]:not([value=''])")]
            : [];
        this.bays = this.baySelect
            ? [...this.baySelect.querySelectorAll("option[value]:not([value=''])")]
            : [];
    }
    start() {
        this.filterVehicles();
        this.filterBays();
    }
    filterVehicles() {
        if (!this.customerSelect || !this.vehicleSelect) {
            return;
        }
        const customerId = this.customerSelect.value;
        const selectedVehicle = this.vehicleSelect.value;
        this.vehicleSelect.innerHTML =
            '<option value="">Choose a vehicle...</option>';
        this.vehicles.forEach(option => {
            if (!customerId ||
                option.dataset.customerId === customerId) {

                this.vehicleSelect.appendChild(
                    option.cloneNode(true)
                );
            }
        });
        const vehicleExists = this.vehicles.some(option =>
            option.value === selectedVehicle &&
            (!customerId || option.dataset.customerId === customerId)
        );
        this.vehicleSelect.value = vehicleExists ? selectedVehicle : "";
    }
    filterBays() {
        if (!this.jobTypeSelect || !this.baySelect) {
            return;
        }
        const jobTypeId = this.jobTypeSelect.value;
        const selectedBay = this.baySelect.value;

        this.baySelect.innerHTML =
            '<option value="">Choose a bay...</option>';
        this.bays.forEach(option => {
            const jobTypeIds =
                (option.dataset.jobTypeIds.match(/\d+/g) || []);

            if (!jobTypeId || jobTypeIds.includes(jobTypeId)) {
                this.baySelect.appendChild(
                    option.cloneNode(true)
                );
            }
        });
        const bayExists = this.bays.some(option => {
            const jobTypeIds =
                (option.dataset.jobTypeIds.match(/\d+/g) || []);
            return option.value === selectedBay &&
                (!jobTypeId || jobTypeIds.includes(jobTypeId));
        });
        this.baySelect.value = bayExists ? selectedBay : "";
    }
}
registry
    .category("public.interactions")
    .add("workshop.work_order_form_interaction", WorkOrderFormInteraction);