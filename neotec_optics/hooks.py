# -*- coding: utf-8 -*-
from __future__ import unicode_literals
from . import __version__

app_name = "neotec_optics"
app_version = __version__
app_title = "Neotec Optics Pro"
app_publisher = "Neotec"
app_description = (
    "ERPNext v15 app for optical retail chains: prescriptions, optical lab "
    "workflow, appointments, insurance claims, contact-lens subscriptions, "
    "warranty/repair tracking and omni-channel loyalty."
)
app_icon = "octicon octicon-eye"
app_color = "blue"
app_email = "info@neotec.app"
app_license = "MIT"

# v15: declare hard dependency so `bench get-app` / CI installs erpnext first
required_apps = ["frappe", "erpnext"]

error_report_email = "support@neotec.app"

fixtures = [
    "Role",
    {
        "doctype": "Custom Field",
        "filters": [
            [
                "name",
                "in",
                [
                    "Employee-os_fathers_name",
                    "Employee-os_nationality",
                    "Employee-os_licenses_sec",
                    "Employee-os_cpr_no",
                    "Employee-os_cpr_expiry",
                    "Employee-os_rp_no",
                    "Employee-os_rp_expiry",
                    "Employee-os_nhra_license",
                    "Employee-os_nhra_expiry",
                    "Employee-os_licenses_col",
                    "Employee-os_sponsor_name",
                    "Employee-os_sponsor_cr",
                    "Employee-os_contract_date",
                    "Employee-os_eo_joining_date",
                    "Employee-os_lmra_joining_date",
                    "Branch-branch_code",
                    "Branch-disabled",
                    "Branch-os_main_col",
                    "Branch-os_user",
                    "Branch-os_sales_sec",
                    "Branch-os_sales_order_naming_series",
                    "Branch-os_sales_invoice_naming_series",
                    "Branch-os_sales_col",
                    "Branch-os_cost_center",
                    "Branch-os_targets_sec",
                    "Branch-os_half_monthly_target",
                    "Branch-os_target",
                    "Branch-os_targets_col",
                    "Branch-os_quarterly_target",
                    "Branch-os_half_yearly_target",
                    "Branch-os_yearly_target",
                    "Branch-os_details_sec",
                    "Branch-warehouse",
                    "Branch-location",
                    "Branch-branch_phone",
                    "Branch-os_email",
                    "Branch-os_details_col",
                    "Branch-os_nhra_license",
                    "Branch-os_nhra_expiry",
                    "Branch-os_cr_no",
                    "Branch-os_cr_expiry",
                    "Customer-old_customer_id",
                    "Customer-os_unverified_loyalty_card_no",
                    "Customer-branch",
                    "Customer-os_details_sec",
                    "Customer-os_detail_bio_col",
                    "Customer-os_short_name",
                    "Customer-os_cpr_no",
                    "Customer-os_date_of_birth",
                    "Customer-os_occupation",
                    "Customer-os_nationality",
                    "Customer-os_permit_sms",
                    "Customer-os_permit_email",
                    "Customer-os_detail_contact_col",
                    "Customer-os_office_number",
                    "Customer-os_mobile_number",
                    "Customer-os_home_number",
                    "Customer-os_other_number",
                    "Customer-os_email",
                    "Customer-os_address",
                    "Customer-os_loyalty_col",
                    "Customer-os_loyalty_activation_date",
                    "Customer-os_loyalty_card_no",
                    "Item Group-item_group_abbr",
                    "Item-manual_item_code",
                    "Item-os_prices_sec",
                    "Item-os_minimum_selling_rate",
                    "Item-os_minimum_selling_2_rate",
                    "Item-os_wholesale_rate",
                    "Item-os_prices_col",
                    "Item-os_cost_price",
                    "Item-gift_card_sec",
                    "Item-is_gift_card",
                    "Item-gift_card_col",
                    "Item-gift_card_value",
                    "Item-gift_card_validity",
                    "Item-os_ignore_cashback",
                    "Item-os_ignore_min_price_validation",
                    "Item-os_commission_sec",
                    "Item-os_has_commission",
                    "Item-os_commission_by",
                    "Item-os_commission_table_sec",
                    "Item-os_commissions",
                    "Item-os_more_info_sec",
                    "Item-os_color",
                    "Item-os_model",
                    "Item-os_size",
                    "Item-os_life_span",
                    "Item-os_more_info_col",
                    "Item-os_promotional_discount",
                    "Item-os_promotion_start_date",
                    "Item-os_promotion_end_date",
                    "Brand-brand_category",
                    "Sales Order-os_order_type",
                    "Sales Order-os_branch",
                    "Sales Order-os_item_type",
                    "Sales Order-os_insurance_sec",
                    "Sales Order-os_is_insurance",
                    "Sales Order-os_membership_no",
                    "Sales Order-os_insurance_col",
                    "Sales Order-os_policy_name",
                    "Sales Order-os_policy_no",
                    "Sales Order-os_approval_no",
                    "Sales Order-os_claim_form_no",
                    "Sales Order-os_sales_person",
                    "Sales Order-os_sales_person_name",
                    "Sales Order-orx_sec",
                    "Sales Order-orx_type",
                    "Sales Order-orx_col",
                    "Sales Order-orx_name",
                    "Sales Order-orx_html_sec",
                    "Sales Order-orx_html",
                    "Sales Order-os_orx_notes",
                    "Sales Order-os_others_sec",
                    "Sales Order-os_type_of_spectacle",
                    "Sales Order-orx_frame_size",
                    "Sales Order-orx_height_type",
                    "Sales Order-orx_height",
                    "Sales Order-os_notes",
                    "Sales Order-os_others_col",
                    "Sales Order-orx_dispensor",
                    "Sales Order-orx_lab",
                    "Sales Order-os_lab_tech",
                    "Sales Order-orx_group_discount",
                    "Sales Order-os_gift_card_sec",
                    "Sales Order-os_gift_card_entry",
                    "Sales Order-os_gift_cards",
                    "Sales Order-os_recall_sec",
                    "Sales Order-os_recall",
                    "Sales Order-os_recall_months",
                    "Sales Order-os_recall_col",
                    "Sales Order-os_recall_reason",
                    "Sales Order Item-os_minimum_selling_rate",
                    "Sales Order Item-os_minimum_selling_2_rate",
                    "Sales Order Item-batch_no",
                    "Sales Order Item-os_spec_part",
                    "Sales Invoice-os_manual_return_dn",
                    "Sales Invoice-os_insurance_sec",
                    "Sales Invoice-os_is_insurance",
                    "Sales Invoice-os_membership_no",
                    "Sales Invoice-os_insurance_col",
                    "Sales Invoice-os_policy_name",
                    "Sales Invoice-os_policy_no",
                    "Sales Invoice-os_approval_no",
                    "Sales Invoice-os_claim_form_no",
                    "Sales Invoice-os_gift_card_sec",
                    "Sales Invoice-os_gift_card_entry",
                    "Sales Invoice-os_gift_cards",
                    "Sales Invoice-os_cashback_sec",
                    "Sales Invoice-os_cashback_receipt",
                    "Sales Invoice-os_cashback_col",
                    "Sales Invoice-os_cashback_balance",
                    "Sales Invoice-os_branch",
                    "Sales Invoice-os_sales_person",
                    "Sales Invoice-os_sales_person_name",
                    "Sales Invoice-orx_sec",
                    "Sales Invoice-orx_type",
                    "Sales Invoice-orx_col",
                    "Sales Invoice-orx_name",
                    "Sales Invoice-orx_html_sec",
                    "Sales Invoice-orx_html",
                    "Sales Invoice-os_orx_notes",
                    "Sales Invoice-os_others_sec",
                    "Sales Invoice-os_type_of_spectacle",
                    "Sales Invoice-orx_frame_size",
                    "Sales Invoice-orx_height_type",
                    "Sales Invoice-orx_height",
                    "Sales Invoice-os_notes",
                    "Sales Invoice-os_others_col",
                    "Sales Invoice-orx_dispensor",
                    "Sales Invoice-orx_lab",
                    "Sales Invoice-os_lab_tech",
                    "Sales Invoice-os_available_loyalty_points",
                    "Sales Invoice-os_loyalty_card_no",
                    "Sales Invoice-orx_group_discount",
                    "Sales Invoice-os_recall_sec",
                    "Sales Invoice-os_recall",
                    "Sales Invoice-os_recall_months",
                    "Sales Invoice-os_recall_col",
                    "Sales Invoice-os_recall_reason",
                    "Sales Invoice Item-os_minimum_selling_rate",
                    "Sales Invoice Item-os_minimum_selling_2_rate",
                    "Sales Invoice Item-os_spec_part",
                    "Sales Invoice Payment-os_in_alt_tab",
                    "Delivery Note-os_branch",
                    "Purchase Invoice-supplier_delivery_note",
                    "Purchase Receipt Item-os_expiry_date",
                    "Payment Entry-os_posting_time",
                    "Payment Entry-os_branch",
                    "Payment Entry-os_gift_card",
                    "Stock Entry-os_reference_stock_transfer",
                    "Loyalty Point Entry-os_custom_loyalty_entry",
                ],
            ]
        ],
    },
    {
        "doctype": "Property Setter",
        "filters": [
            [
                "name",
                "in",
                [
                    "Customer-naming_series-options",
                    "Customer-search_fields",
                    "Item-quick_entry",
                    "Item-naming_series-options",
                    "Batch-search_fields",
                    "Batch-expiry_date-bold",
                    "Sales Order-naming_series-read_only",
                    "Sales Order-order_type-hidden",
                    "Sales Order-set_warehouse-read_only",
                    "Sales Order-po_no-hidden",
                    "Sales Order-more_info-hidden",
                    "Sales Order-printing_details-hidden",
                    "Sales Order-section_break_78-hidden",
                    "Sales Order-sales_team_section_break-hidden",
                    "Sales Order-section_break1-hidden",
                    "Sales Order-subscription_section-hidden",
                    "Sales Order Item-delivery_date-in_list_view",
                    "Sales Order Item-amount-columns",
                    "Sales Invoice-naming_series-read_only",
                    "Sales Invoice Item-cost_center-default",
                    "Sales Invoice Item-item_code-columns",
                    "Sales Invoice Item-qty-columns",
                    "Delivery Note Item-cost_center-default",
                ],
            ]
        ],
    },
]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/neotec_optics/css/neotec_optics.css"
app_include_js = "/assets/js/neotec_optics.min.js"

# include js, css files in header of web template
# web_include_css = "/assets/neotec_optics/css/neotec_optics.css"
# web_include_js = "/assets/neotec_optics/js/neotec_optics.js"

# include js in page
page_js = {"pos": "public/js/pos.js", "point-of-sale": "public/js/point_of_sale.js"}

# include js in doctype views
doctype_js = {
    "Sales Order": "public/js/transaction_controller.js",
    "Sales Invoice": "public/js/transaction_controller.js",
    "Delivery Note": "public/js/transaction_controller.js",
}
doctype_list_js = {
    "Sales Invoice": "public/js/sales_invoice_list.js",
    "Stock Entry": "public/js/stock_entry_list.js",
}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Website user home page (by function)
# get_website_user_home_page = "neotec_optics.utils.get_home_page"

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Installation
# ------------

# before_install = "neotec_optics.install.before_install"
# after_install = "neotec_optics.install.after_install"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "neotec_optics.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# Document Events
# ---------------
# Hook on document methods and events

doc_events = {
    "Delivery Note": {
        "validate": "neotec_optics.doc_events.delivery_note.validate",
        "on_submit": "neotec_optics.doc_events.delivery_note.on_submit",
    },
    "Purchase Receipt": {
        "before_save": "neotec_optics.doc_events.purchase_receipt.before_validate",
        "validate": "neotec_optics.doc_events.purchase_receipt.validate",
        "on_submit": "neotec_optics.doc_events.purchase_receipt.set_batch_references",
    },
    "Sales Order": {
        "before_naming": "neotec_optics.doc_events.sales_order.before_naming",
        "validate": "neotec_optics.doc_events.sales_order.validate",
        "before_insert": "neotec_optics.doc_events.sales_order.before_insert",
        "before_save": "neotec_optics.doc_events.sales_order.before_save",
        "before_submit": "neotec_optics.doc_events.sales_order.before_submit",
        "on_update": "neotec_optics.doc_events.sales_order.on_update",
        "before_cancel": "neotec_optics.doc_events.sales_order.before_cancel",
    },
    "Customer": {
        "before_insert": "neotec_optics.doc_events.customer.before_insert",
        "before_save": "neotec_optics.doc_events.customer.before_save",
    },
    "Item": {
        "before_naming": "neotec_optics.doc_events.item.before_naming",
        "autoname": "neotec_optics.doc_events.item.autoname",
        "validate": "neotec_optics.doc_events.item.validate",
        "after_insert": "neotec_optics.doc_events.item.after_insert",
        "before_save": "neotec_optics.doc_events.item.before_save",
        "before_insert": "neotec_optics.doc_events.item.custom_autoname_before_insert"
    },
    "Serial No": {
        "after_insert": "neotec_optics.doc_events.serial_no.after_insert",
        "on_trash": "neotec_optics.doc_events.serial_no.on_trash",
    },
    "Sales Invoice": {
        "before_naming": "neotec_optics.doc_events.sales_invoice.before_naming",
        "validate": "neotec_optics.doc_events.sales_invoice.validate",
        "before_insert": "neotec_optics.doc_events.sales_invoice.before_insert",
        "before_save": "neotec_optics.doc_events.sales_invoice.before_save",
        "before_submit": "neotec_optics.doc_events.sales_invoice.before_submit",
        "on_submit": "neotec_optics.doc_events.sales_invoice.on_submit",
        "on_update_after_submit": "neotec_optics.doc_events.sales_invoice.on_update_after_submit",  # noqa
        "before_cancel": "neotec_optics.doc_events.sales_invoice.before_cancel",
        "on_cancel": "neotec_optics.doc_events.sales_invoice.on_cancel",
    },
    "Payment Entry": {
        "validate": "neotec_optics.doc_events.payment_entry.validate",
        "before_insert": "neotec_optics.doc_events.payment_entry.before_insert",
        "before_save": "neotec_optics.doc_events.payment_entry.before_save",
        "on_submit": "neotec_optics.doc_events.payment_entry.on_submit",
        "on_cancel": "neotec_optics.doc_events.payment_entry.on_cancel",
    },
    "Journal Entry": {"on_cancel": "neotec_optics.doc_events.journal_entry.on_cancel"},
    "*": {
        "after_insert": "neotec_optics.api.sms.process",
        "on_update": "neotec_optics.api.sms.process",
        "on_submit": "neotec_optics.api.sms.process",
        "on_update_after_submit": "neotec_optics.api.sms.process",
        "on_cancel": "neotec_optics.api.sms.process",
    },
}

# Scheduled Tasks
# ---------------

scheduler_events = {
    # "all": ["neotec_optics.tasks.all"],
    "daily": [
        "neotec_optics.api.gift_card.write_off_expired_gift_cards",
        "neotec_optics.api.email_alerts.process",
        "neotec_optics.api.sales_invoice.write_off_expired_credit_notes",
        # -- new in Neotec Optics Pro --
        "neotec_optics.neotec_optics_pro.tasks.send_appointment_reminders",
        "neotec_optics.neotec_optics_pro.tasks.generate_due_lens_subscription_orders",
        "neotec_optics.neotec_optics_pro.tasks.notify_expiring_prescriptions",
        "neotec_optics.neotec_optics_pro.tasks.escalate_stale_warranty_claims",
    ],
    "hourly": [
        "neotec_optics.neotec_optics_pro.tasks.sync_pending_insurance_claims",
    ],
    # "weekly": ["neotec_optics.tasks.weekly"],
    # "monthly": ["neotec_optics.tasks.monthly"],
}

# Standard Portal Menu Items (self-service for patients / customers)
# -------------------------------------------------------------------
standard_portal_menu_items = [
    {"title": "My Appointments", "route": "/appointments", "reference_doctype": "Eye Test Appointment"},
    {"title": "My Prescriptions", "route": "/prescriptions", "reference_doctype": "Optical Prescription"},
    {"title": "My Lens Subscription", "route": "/lens-subscriptions", "reference_doctype": "Contact Lens Subscription"},
]

# Testing
# -------

before_tests = "neotec_optics.api.install.setup_defaults"

# Overriding Whitelisted Methods
# ------------------------------

override_whitelisted_methods = {
    "erpnext.accounts.doctype.sales_invoice.pos.get_pos_data": "neotec_optics.api.pos.get_pos_data",  # noqa
    "erpnext.accounts.doctype.sales_invoice.pos.make_invoice": "neotec_optics.api.pos.make_invoice",  # noqa
    "erpnext.selling.page.point_of_sale.point_of_sale.search_serial_or_batch_or_barcode_number": "neotec_optics.api.sales_invoice.search_serial_or_batch_or_barcode_number",  # noqa
    "erpnext.selling.page.point_of_sale.point_of_sale.get_items": "neotec_optics.api.pos.get_items",  # noqa
    # TODO: when PR #18111 is merged
    "erpnext.accounts.doctype.loyalty_program.loyalty_program.get_loyalty_program_details": "neotec_optics.api.pos.get_loyalty_program_details",  # noqa
    "erpnext.stock.get_item_details.get_item_details": "neotec_optics.api.item.get_item_details",  # noqa
}

# Jinja Environment Customizations
# --------------------------------

jenv = {
    "methods": [
        "get_optical_items:neotec_optics.utils.helpers.get_optical_items",
        "get_amounts:neotec_optics.utils.helpers.get_amounts",
        "get_ref_so_date:neotec_optics.api.sales_invoice.get_ref_so_date",
        "get_payments:neotec_optics.api.sales_invoice.get_payments",
        "get_salary_component_by_type:neotec_optics.api.leave_application.get_salary_component_by_type",  # noqa
        "get_leave_balance:neotec_optics.api.leave_application.get_leave_balance",
        "get_salary_slips_from_payroll_entry:neotec_optics.api.salary_slip.get_salary_slip_docs_from_payroll_entry",  # noqa
        "get_credit_notes:neotec_optics.api.sales_invoice.get_credit_notes",
        "get_loyalty_points_earned:neotec_optics.api.sales_invoice.get_loyalty_points_earned",
    ]
}
