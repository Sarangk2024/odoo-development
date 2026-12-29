/** @odoo-module */
import { PosOrderline } from "@point_of_sale/app/models/pos_order_line";
import { patch } from "@web/core/utils/patch";

const SPARE_TYPE_LABELS = {
    genuine: "Genuine",
    oem_oes: "OEM/OES",
    after_market: "After Market",
};

patch(PosOrderline.prototype, {
    getDisplayData() {
        const rawType = this.product_id?.spare_type;
        return {
            ...super.getDisplayData(),
            spare_type: SPARE_TYPE_LABELS[rawType] || rawType || "",
        };
    },
});
