# -*- coding: utf-8 -*-
# Copyright (c) 2026, ERPNext Community and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class EyeTestAppointment(Document):

	def validate(self):
		self.check_double_booking()

	def check_double_booking(self):
		if not (self.optometrist and self.appointment_date and self.appointment_time):
			return
		clash = frappe.db.exists(
			"Eye Test Appointment",
			{
				"name": ["!=", self.name],
				"optometrist": self.optometrist,
				"appointment_date": self.appointment_date,
				"appointment_time": self.appointment_time,
				"status": ["not in", ["Cancelled", "No Show"]],
			},
		)
		if clash:
			frappe.throw(
				frappe._(
					"{0} already has an appointment at this date and time."
				).format(self.optometrist)
			)

	@frappe.whitelist()
	def mark_completed(self, prescription=None):
		self.status = "Completed"
		if prescription:
			self.linked_prescription = prescription
		self.save()
		return self.name

