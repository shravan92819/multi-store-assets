import frappe

@frappe.whitelist()
def get_user_stores():
    """Return list of stores (warehouses) allowed for logged-in user"""
    user = frappe.session.user

    if user == "Administrator":
        return []

    stores = frappe.get_all(
        "Store User Mapping",
        filters={"user": user},
        pluck="store"
    )

    return stores
