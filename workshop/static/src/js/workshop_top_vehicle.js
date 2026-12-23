/** @odoo-module **/

import { Interaction } from "@web/public/interaction";
import { registry } from "@web/core/registry";
import { rpc } from "@web/core/network/rpc";
import { renderToElement } from "@web/core/utils/render";

export class GetTopVehicle extends Interaction {
    static selector = ".top_vehicle";
    async willStart() {
        this.result = await rpc("/get_top_vehicle", {});
    }
    start() {
        if (this.result && this.result.vehicles) {
            const content = renderToElement("workshop.top_vehicle", {
                vehicles: this.result.vehicles,
            });
            this.el.replaceChildren(content);
        }
    }
}
registry
    .category("public.interactions")
    .add("workshop.get_top_vehicles", GetTopVehicle);
