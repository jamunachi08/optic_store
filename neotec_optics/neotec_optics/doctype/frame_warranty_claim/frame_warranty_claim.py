# -*- coding: utf-8 -*-
# Copyright (c) 2026, ERPNext Community and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class FrameWarrantyClaim(Document):

	def validate(self):
		self.set_warranty_end_date()

	def set_warranty_end_date(self):
		if self.purchase_date and self.warranty_period_months:
			from frappe.utils import add_months
			self.warranty_end_date = add_months(self.purchase_date, int(self.warranty_period_months))

	def is_under_warranty(self):
		from frappe.utils import getdate, today
		return bool(self.warranty_end_date and getdate(self.warranty_end_date) >= getdate(today()))

