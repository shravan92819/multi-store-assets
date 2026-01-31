# Copyright (c) 2026, Brocode solutions and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class StoreUserMapping(Document):
    pass


def validate(doc, method):
    existing = frappe.db.exists(
        "Store User Mapping",
        {"user": doc.user, "name": ["!=", doc.name]}
    )
    if existing:
        frappe.throw(f"User {doc.user} is already mapped to a store")
