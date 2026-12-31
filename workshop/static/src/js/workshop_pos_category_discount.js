/** @odoo-module */
import { patch } from "@web/core/utils/patch";
import { PosStore } from "@point_of_sale/app/services/pos_store";

patch(PosStore.prototype, {
    async processServerData() {
        await super.processServerData(...arguments);

        const isCategoryDiscountEnabled = this.config.category_wise_discount;
        console.log("Category Wise Discount Enabled:", isCategoryDiscountEnabled);

        if (isCategoryDiscountEnabled) {
            const categories = this.models["pos.category"].getAll();
            for (const category of categories) {
                console.log(`Category: ${category.name} | Discount: ${category.discount}`);
            }
        }
    },
});
