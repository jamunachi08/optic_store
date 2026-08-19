# -*- coding: utf-8 -*-
# Copyright (c) 2026, ERPNext Community and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class InsuranceClaim(Document):

	def validate(self):
		self.validate_claim_amount()

	def validate_claim_amount(self):
		if not self.sales_invoice:
			return
		grand_total = frappe.db.get_value("Sales Invoice", self.sales_invoice, "grand_total") or 0
		if self.claim_amount and self.claim_amount > grand_total:
			frappe.throw(
				frappe._("Claim Amount cannot exceed the Sales Invoice Grand Total ({0})").format(grand_total)
			)

	@frappe.whitelist()
	def submit_claim(self):
		self.status = "Submitted"
		self.submitted_date = frappe.utils.today()
		self.save()
		return self.name

