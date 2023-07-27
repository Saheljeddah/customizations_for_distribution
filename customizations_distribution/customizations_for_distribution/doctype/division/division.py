# Copyright (c) 2022, Peniel Technology LLC and contributors
# For license information, please see license.txt

import frappe
from frappe import _
from frappe.exceptions import DuplicateEntryError
from frappe.model.document import Document


class Division(Document):

	def on_update(self):
		frappe.enqueue(method=self.set_permissions)

	def set_permissions(self):
		# add user permissions
		for user in self.users:
			if not frappe.db.exists("User", user.user):
				frappe.throw(_("User {0} does not exist!").format(user))

			for field in self.permissions:
				try:
					perm = frappe.new_doc("User Permission")
					perm.user = user.user
					perm.allow = field.document_type
					perm.for_value = field.document_name
					perm.is_default = field.is_default
					if(field.applicable_for):
						perm.apply_to_all_doctypes = 0
						perm.applicable_for = field.applicable_for
					perm.save(ignore_permissions=True)
				except DuplicateEntryError:
					continue
