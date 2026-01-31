import frappe

def asset_request_permission_query(user):
    if not user:
        user = frappe.session.user

    # System Manager sees everything
    if "System Manager" in frappe.get_roles(user):
        return ""

    return f"""
        `tabAsset Request`.store IN (
            SELECT store
            FROM `tabStore User Mapping`
            WHERE user = '{user}'
        )
    """

def warehouse_permission_query(user):
    if not user:
        user = frappe.session.user

    if "System Manager" in frappe.get_roles(user):
        return ""

    return f"""
        `tabWarehouse`.name IN (
            SELECT store
            FROM `tabStore User Mapping`
            WHERE user = '{user}'
        )
    """



def get_store_condition(user):
    if user == "Administrator":
        return ""

    stores = frappe.get_all(
        "Store User Mapping",
        filters={"user": user},
        pluck="store"
    )

    if not stores:
        return "1=0"

    return f"`tabAsset Request`.store in {tuple(stores)}"


def get_permission_query_conditions(user):
    roles = frappe.get_roles(user)

    # System Manager sees all
    if "System Manager" in roles:
        return ""

    # Store Manager OR Group Store Manager
    if "Store Manager" in roles or "Group Store Manager" in roles:

        stores = frappe.get_all(
            "Store User Mapping",
            filters={"user": user},
            pluck="store"
        )

        if not stores:
            return "1=0"

        escaped_stores = ", ".join(frappe.db.escape(s) for s in stores)

        return f"`tabStock Entry`.`from_warehouse` IN ({escaped_stores})"

    # Everyone else sees nothing
    return "1=0"
