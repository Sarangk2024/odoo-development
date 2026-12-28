/** @odoo-module **/

import { Interaction } from "@web/public/interaction";
import { registry } from "@web/core/registry";
import { rpc } from "@web/core/network/rpc";
import { renderToElement } from "@web/core/utils/render";

export class GetTopVehicle extends Interaction {
    static selector = ".s_workshop_top_vehilce";

    async willStart() {
        this.result = await rpc("/get_top_vehicle", {});
    }

    start() {
        if (this.result) {
            const carouselId = `vehicleCarousel_${Math.floor(Math.random() * 1000)}`;
            this.el.replaceChildren(
                renderToElement("workshop.top_vehicle", {
                    result: this.result,
                    carouselId: carouselId,
                })
            );
        }
    }
}

registry.category("public.interactions").add("get_top_vehicle", GetTopVehicle);



// /** @odoo-module **/
//
// import { Interaction } from "@web/public/interaction";
// import { registry } from "@web/core/registry";
// import { rpc } from "@web/core/network/rpc";
// import { renderToElement } from "@web/core/utils/render";
//
// export class GetTopVehicle extends Interaction {
//     static selector = ".s_workshop_top_vehilce";
//
//     async willStart() {
//         this.result = await rpc("/get_top_vehicle", {});
//     }
//     start() {
//         if (this.result) {
//             this.el.replaceChildren(
//                 renderToElement("workshop.top_vehicle", {
//                     result: this.result,
//                 })
//             );
//         }
//     }
// }
//
// registry.category("public.interactions").add("get_top_vehicle", GetTopVehicle);
