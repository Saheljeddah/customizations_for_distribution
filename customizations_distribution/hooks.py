from . import __version__ as app_version

app_version = app_version
app_name = "customizations_distribution"
app_title = "Customizations for Distribution"
app_publisher = "Peniel Technology LLC"
app_description = "Customizations for Distributions"
app_icon = "octicon octicon-file-directory"
app_color = "grey"
app_email = "developer@penieltech.com"
app_license = "Proprietary"

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/customizations_distribution/css/customizations_distribution.css"
# app_include_js = "/assets/customizations_distribution/js/customizations_distribution.js"

# include js, css files in header of web template
# web_include_css = "/assets/customizations_distribution/css/customizations_distribution.css"
# web_include_js = "/assets/customizations_distribution/js/customizations_distribution.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "customizations_distribution/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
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

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Installation
# ------------

# before_install = "customizations_distribution.install.before_install"
# after_install = "customizations_distribution.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "customizations_distribution.uninstall.before_uninstall"
# after_uninstall = "customizations_distribution.uninstall.after_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "customizations_distribution.notifications.get_notification_config"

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

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
# 	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"customizations_distribution.tasks.all"
# 	],
# 	"daily": [
# 		"customizations_distribution.tasks.daily"
# 	],
# 	"hourly": [
# 		"customizations_distribution.tasks.hourly"
# 	],
# 	"weekly": [
# 		"customizations_distribution.tasks.weekly"
# 	]
# 	"monthly": [
# 		"customizations_distribution.tasks.monthly"
# 	]
# }

# Testing
# -------

# before_tests = "customizations_distribution.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "customizations_distribution.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "customizations_distribution.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]


# User Data Protection
# --------------------

user_data_fields = [
	{
		"doctype": "{doctype_1}",
		"filter_by": "{filter_by}",
		"redact_fields": ["{field_1}", "{field_2}"],
		"partial": 1,
	},
	{"doctype": "{doctype_2}", "filter_by": "{filter_by}", "partial": 1,},
	{"doctype": "{doctype_3}", "strict": False,},
	{"doctype": "{doctype_4}"},
]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"customizations_distribution.auth.validate"
# ]

fixtures = [
	{"dt": "Module Profile", "filters": [["name", "=", "Distribution"]],},
	{"dt": "Energy Point Settings"},
]
