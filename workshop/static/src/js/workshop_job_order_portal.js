/** @odoo-module **/

import { Interaction } from "@web/public/interaction";
import { registry } from "@web/core/registry";

export class WorkOrderFormInteraction extends Interaction {
    static selector = ".o_workshop_work_order_form";
    dynamicContent = {
        "select[name='customer_name']": {
            "t-on-change": () => this.filterVehiclesByCustomer(),
        },
    };
    setup() {
        this.customerSelect = this.el.querySelector("select[name='customer_name']");
        this.vehicleSelect = this.el.querySelector("select[name='vehicle_name']");
        this.allVehicleOptions = this.vehicleSelect
            ? Array.from(this.vehicleSelect.querySelectorAll("option[value]:not([value=''])"))
            : [];
    }
    start() {
        this.filterVehiclesByCustomer();
    }
    filterVehiclesByCustomer() {
        if (!this.customerSelect || !this.vehicleSelect)
            return;
        const selectedCustomerId = this.customerSelect.value;
        const currentVehicleId = this.vehicleSelect.value;
        const placeholderOption = this.vehicleSelect.querySelector("option[value='']");
        this.vehicleSelect.innerHTML = "";
        if (placeholderOption)
            this.vehicleSelect.appendChild(placeholderOption);
        const matchingOptions = this.allVehicleOptions.filter((option) => {
            if (!selectedCustomerId)
                return true
            return option.dataset.customerId === selectedCustomerId;
        });
        matchingOptions.forEach((option) => {
            this.vehicleSelect.appendChild(option);
        });
        const isCurrentStillValid = matchingOptions.some((opt) => opt.value === currentVehicleId);
        this.vehicleSelect.value = isCurrentStillValid ? currentVehicleId : "";
    }
}
registry
    .category("public.interactions")
    .add("workshop.work_order_form_interaction", WorkOrderFormInteraction);
