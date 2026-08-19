# -*- coding: utf-8 -*-
# Copyright (c) 2026, ERPNext Community and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class ContactLensSubscription(Document):

	def validate(self):
		if not self.next_delivery_date:
			self.next_delivery_date = self.start_date

	@frappe.whitelist()
	def pause(self):
		self.status = "Paused"
		self.save()

	@frappe.whitelist()
	def resume(self):
		self.status = "Active"
		self.save()

	@frappe.whitelist()
	def cancel(self):
		self.status = "Cancelled"
		self.save()

	def push_next_delivery_date(self):
		from frappe.utils import add_months, getdate
		months = {
			"Monthly": 1,
			"Bi-Monthly": 2,
			"Quarterly": 3,
			"Semi-Annual": 6,
		}.get(self.frequency, 1)
		self.next_delivery_date = add_months(getdate(self.next_delivery_date), months)

