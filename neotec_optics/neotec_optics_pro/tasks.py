# -*- coding: utf-8 -*-
# Copyright (c) 2026, ERPNext Community and contributors
# For license information, please see license.txt
"""
Scheduled jobs for the Neotec Optics Pro feature set (appointments, contact
lens subscriptions, prescription expiry alerts, insurance claims and
warranty claims). Registered in hooks.py -> scheduler_events.
"""
import frappe
from frappe.utils import add_days, getdate, today, add_to_date, nowdate


def send_appointment_reminders():
	"""Send an SMS/Email reminder to patients with an appointment tomorrow."""
	tomorrow = add_days(today(), 1)
	appointments = frappe.get_all(
		"Eye Test Appointment",
		filters={
			"appointment_date": tomorrow,
			"reminder_sent": 0,
			"status": ["in", ["Scheduled", "Confirmed"]],
		},
		fields=["name", "patient", "appointment_time", "branch"],
	)
	for appt in appointments:
		mobile = frappe.db.get_value("Customer", appt.patient, "mobile_no")
		message = frappe._(
			"Reminder: you have an eye test appointment tomorrow at {0} ({1})."
		).format(appt.appointment_time, appt.branch)
		try:
			if mobile:
				from frappe.core.doctype.sms_settings.sms_settings import send_sms

				send_sms([mobile], message)
			frappe.db.set_value("Eye Test Appointment", appt.name, "reminder_sent", 1)
		except Exception:
			frappe.log_error(
				title="Eye Test Appointment reminder failed", message=frappe.get_traceback()
			)


def generate_due_lens_subscription_orders():
	"""Auto-create a Sales Order for every active subscription due today."""
	due = frappe.get_all(
		"Contact Lens Subscription",
		filters={
			"status": "Active",
			"auto_create_sales_order": 1,
			"next_delivery_date": ["<=", today()],
		},
		fields=["name"],
	)
	for row in due:
		sub = frappe.get_doc("Contact Lens Subscription", row.name)
		try:
			so = frappe.get_doc(
				{
					"doctype": "Sales Order",
					"customer": sub.customer,
					"delivery_date": sub.next_delivery_date,
					"items": [
						{
							"item_code": sub.item,
							"qty": sub.quantity_per_delivery or 1,
							"delivery_date": sub.next_delivery_date,
						}
					],
				}
			)
			so.insert(ignore_permissions=True)
			sub.last_order = so.name
			sub.push_next_delivery_date()
			sub.save(ignore_permissions=True)
		except Exception:
			frappe.log_error(
				title=f"Contact Lens Subscription order failed: {sub.name}",
				message=frappe.get_traceback(),
			)


def notify_expiring_prescriptions():
	"""Remind customers whose Optical Prescription expires within 14 days."""
	upcoming = add_days(today(), 14)
	prescriptions = frappe.get_all(
		"Optical Prescription",
		filters={"expiry_date": ["between", [today(), upcoming]], "docstatus": ["!=", 2]},
		fields=["name", "customer", "customer_name", "expiry_date"],
	)
	for rx in prescriptions:
		mobile = frappe.db.get_value("Customer", rx.customer, "mobile_no")
		if not mobile:
			continue
		message = frappe._(
			"Hi {0}, your eyewear prescription expires on {1}. Book a free re-check at your nearest branch."
		).format(rx.customer_name, rx.expiry_date)
		try:
			from frappe.core.doctype.sms_settings.sms_settings import send_sms

			send_sms([mobile], message)
		except Exception:
			frappe.log_error(
				title="Prescription expiry reminder failed", message=frappe.get_traceback()
			)


def escalate_stale_warranty_claims():
	"""Flag Frame Warranty Claims stuck in 'Reported'/'Under Inspection' > 3 days."""
	stale_before = add_days(today(), -3)
	stale = frappe.get_all(
		"Frame Warranty Claim",
		filters={
			"status": ["in", ["Reported", "Under Inspection"]],
			"creation": ["<", stale_before],
		},
		fields=["name", "customer", "status"],
	)
	if not stale:
		return
	recipients = frappe.get_all(
		"Has Role", filters={"role": "Sales Manager"}, fields=["parent"]
	)
	emails = [r.parent for r in recipients if "@" in (r.parent or "")]
	if not emails:
		return
	frappe.sendmail(
		recipients=emails,
		subject=frappe._("{0} warranty claim(s) pending action").format(len(stale)),
		message=frappe.render_template(
			"<p>The following warranty claims have been open for more than 3 days:</p><ul>{% for row in claims %}<li>{{ row.name }} - {{ row.customer }} ({{ row.status }})</li>{% endfor %}</ul>",
			{"claims": stale},
		),
	)


def sync_pending_insurance_claims():
	"""
	Placeholder hourly sync point for insurer API integration.
	Sites can override this via a Server Script or custom app to call the
	insurer's claim-status API and update `Insurance Claim.status`.
	"""
	pending = frappe.get_all(
		"Insurance Claim", filters={"status": "Submitted"}, fields=["name"]
	)
	if pending:
		frappe.logger("neotec_optics").info(
			f"{len(pending)} insurance claim(s) awaiting insurer response sync."
		)
