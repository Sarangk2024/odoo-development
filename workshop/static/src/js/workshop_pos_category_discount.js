/** @odoo-module **/

import { Component, onWillStart } from "@odoo/owl";
import { useService } from "@web/core/utils/hooks";

export class MyCustomComponent extends Component {
    setup() {
        this.orm = useService("orm");
        onWillStart(async () => {
            const records = await this.orm.searchRead(
                "pos.category",
                [],
                ["discount"]
            );
            this.partnerName = records[0].name;
        });
    }
}
