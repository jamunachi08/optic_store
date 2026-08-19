# Changelog — Neotec Optics

All notable changes to this app are documented here.
Format loosely follows [Keep a Changelog](https://keepachangelog.com/).

## [1.0.0] — 2026-08-19

Initial Neotec release. Rebuilt for **ERPNext v15 / Frappe Framework v15**
on top of the original `optic_store` app (9T9IT, MIT), with a new "Pro"
feature layer added on top.

### Added — new in this release
- **Eye Test Appointment** — branch/optometrist scheduling, automatic
  double-booking prevention, `mark_completed()` whitelisted method linking
  to the resulting `Optical Prescription`
- **Insurance Claim** — claim vs. sales invoice, claim vs. approved
  amount validation, status pipeline (Draft → Submitted → Under Review →
  Approved/Rejected → Paid)
- **Contact Lens Subscription** — recurring auto-replenishment
  (Monthly/Bi-Monthly/Quarterly/Semi-Annual), auto-creates a Sales Order
  on the due date and advances the next delivery date
- **Frame Warranty Claim** — warranty window auto-computed from the
  Sales Invoice posting date, issue tracking, replacement/repair
  resolution
- Scheduled jobs: appointment SMS reminders, prescription-expiry
  reminders (against the existing `expiry_date` field), stale
  warranty-claim escalation email, hourly insurance-claim sync
  placeholder, daily subscription order generation
- Patient self-service portal menu: My Appointments, My Prescriptions,
  My Lens Subscription
- New role: `Optometrist`
- v15 packaging: `pyproject.toml` with `[tool.bench.frappe-dependencies]`
  (`frappe`/`erpnext` `>=15.0.0,<16.0.0`), `hooks.py` `required_apps`

### Changed
- App renamed end-to-end: `optic_store` → `neotec_optics` (package,
  module, `modules.txt`, every doctype's `module` field, config file,
  `optic_store_pro` → `neotec_optics_pro` subpackage)
- `app_title` → "Neotec Optics", `app_publisher` → "Neotec"

### Unchanged (carried over from the original app)
POS branch overrides, Optical Lab workflow, Cashback Program, Gift Cards,
Group Discounts, Stock Transfer between branches, HR/payroll settings,
XZ (POS shift) reporting, all existing reports.

### Roadmap (not in this release)
See README.md — webcam-based frame try-on / PD self-measurement, live
insurer API adapters, e-commerce channel sync for lens subscriptions,
WhatsApp Business API channel.
