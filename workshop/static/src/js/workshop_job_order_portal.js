/** @odoo-module **/
import {Interaction} from "@web/public/interaction";
import {registry} from "@web/core/registry";

export class WorkOrderFormInteraction extends Interaction {
    static selector = ".o_workshop_work_order_form";
    dynamicContent = {
        "select[name='customer_name']": {
            "t-on-change": () => this.filterVehicles(),
        },
        "select[name='job_type_name']": {
            "t-on-change": () => this.filterBays(),
        },
        "input[name='appointment_date_start']": {
            "t-on-change": () => this.checkDate(),
        },
        "input[name='appointment_date_end']": {
            "t-on-change": () => this.checkDate(),
        },
    };

    setup() {
        this.customerSelect = this.el.querySelector("[name='customer_name']");
        this.vehicleSelect = this.el.querySelector("[name='vehicle_name']");
        this.jobTypeSelect = this.el.querySelector("[name='job_type_name']");
        this.baySelect = this.el.querySelector("[name='bay_name']");
        this.dateStartSelect = this.el.querySelector("[name='appointment_date_start']");
        this.dateEndSelect = this.el.querySelector("[name='appointment_date_end']");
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
        this.checkDate()
    }

    checkDate() {
        const dateValueStart = this.dateStartSelect.value;
        const dateValueEnd = this.dateEndSelect.value;
        if (!dateValueStart) return;
        const selectedStartDate = new Date(dateValueStart);
        const selectedEndDate = new Date(dateValueEnd);
        selectedStartDate.setHours(0, 0, 0, 0);
        selectedEndDate.setHours(0, 0, 0, 0);
        const today = new Date();
        today.setHours(0, 0, 0, 0);

        console.log(selectedEndDate,selectedStartDate)
        const dateError = document.getElementById('dateError');
        
        if (selectedStartDate < today || selectedStartDate > selectedEndDate) {
            dateError.textContent = 'Please Choose Valid Date';
            dateError.style.color = 'red';
            dateError.style.display = 'block';
            this.dateStartSelect.value = formattedDate;
        } else {
            // this.dateEndSelect.value = today;
            dateError.style.display = 'none';
        }
    }


    filterVehicles() {
        if (!this.customerSelect)
            return;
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
        if (!this.jobTypeSelect) {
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
