# Copyright (c) 2026, Brocode solutions and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class AssetRequest(Document):

    def on_update(self):
        # Trigger only once
        if self.state == "Approved" and not self.stock_entry:
            self.create_stock_entry()

    def create_stock_entry(self):
        stock_entry = frappe.get_doc({
            "doctype": "Stock Entry",
            "stock_entry_type": "Material Issue",
            "from_warehouse": self.store,
            "items": [
                {
                    "item_code": self.item,
                    "qty": self.qty,
                    "warehouse": self.store
                }
            ]
        })

        stock_entry.insert(ignore_permissions=True)
        stock_entry.submit()

        self.stock_entry = stock_entry.name
        self.state = "Issued"
        self.save(ignore_permissions=True)
