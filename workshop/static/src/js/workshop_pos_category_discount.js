/** @odoo-module */
import { patch } from "@web/core/utils/patch";
import { PosStore } from "@point_of_sale/app/services/pos_store";
import { useService } from "@web/core/utils/hooks";

import { PosOrderline } from "@point_of_sale/app/models/pos_order_line";

// patch(PosStore.prototype, {
//     async processServerData() {
//         await super.processServerData(...arguments);
//         const isCategoryDiscountEnabled = this.config.workshop_category_wise_discount;
//
//         if (isCategoryDiscountEnabled) {
//             const categories = this.models["pos.category"].getAll();
//             for (const category of categories) {
//                 console.log(`Category: ${category.name} | Max Discount: ${category.discount}`);
//             }
//         }
//     },
// });

patch(PosOrderline.prototype, {
    setDiscount(discount) {
        const parsedDiscount = parseFloat(discount) || 0;
        const MAX_COMMON_DISCOUNT = 15.0;

        if (parsedDiscount > MAX_COMMON_DISCOUNT)
            console.log("asdfghfdssdfg")


        super.setDiscount(...arguments);
        console.log("Product:", this.product_id.display_name, "| Applied Discount (%):", this.discount);
    },
});