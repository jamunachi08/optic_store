# Neotec Optics

**Version 1.0.0** · ERPNext v15 / Frappe Framework v15 · [Changelog](CHANGELOG.md)

**Optical Retail — for ERPNext v15 / Frappe Framework v15**

An app for optical retail chains, under the Neotec brand — a v15-compatible
upgrade of the original `optic_store` app (originally by 9T9IT, MIT
licensed), which already had a mature retail core: Optical Prescription,
Optical Lab workflow, Branch-aware POS overrides, Cashback Program, Gift
Cards, Group Discounts, Stock Transfer between branches, and XZ (POS shift)
reporting.

## What's new in Neotec Optics (v1.0.0)

Added on top of the original doctype set, drawing on global optical-retail
practice (Eyefinity/OfficeMate, RevolutionEHR, Vision Source) and general
retail-subscription trends:

| Feature | Doctype(s) | Why it matters |
|---|---|---|
| **Appointment scheduling** — book eye tests per branch/optometrist, double-booking prevention, automatic SMS reminders, links to the resulting prescription | `Eye Test Appointment` | Turns the store from walk-in-only into a bookable clinic — the #1 gap vs. dedicated optical-practice software |
| **Insurance claims** — track vision-insurance claims against a Sales Invoice, claim vs. approved amount, status pipeline | `Insurance Claim` | Vision insurance (VSP/EyeMed-style) is a large share of optical revenue in many markets |
| **Contact lens subscriptions** — recurring auto-replenishment orders (Monthly/Bi-Monthly/Quarterly/Semi-Annual), auto-creates Sales Orders on the due date | `Contact Lens Subscription` | Matches the "subscribe & save" model used by 1-800 Contacts, Warby Parker etc.; drives recurring revenue |
| **Frame warranty & repair claims** — auto-computed warranty window from the Sales Invoice, issue tracking, replacement/repair resolution | `Frame Warranty Claim` | Standard after-sales workflow missing from the original app |
| **Prescription expiry reminders** | scheduled job against the existing `Optical Prescription.expiry_date` | Drives repeat visits without adding a new doctype |
| **Patient self-service portal** | portal menu: My Appointments, My Prescriptions, My Lens Subscription | Reduces front-desk phone volume |
| **New role** | `Optometrist` | Scoped access for clinical staff |

The original modules are untouched and fully intact: POS overrides,
loyalty/cashback engine, gift cards, group discounts, HR/payroll settings,
stock transfer between branches, and all existing reports.

## Installation (ERPNext v15)

```bash
bench get-app neotec_optics /path/to/neotec_optics
bench --site your-site.local install-app neotec_optics
bench --site your-site.local migrate
```

Requires `frappe` and `erpnext` v15 (declared via `required_apps` in
`hooks.py` and `pyproject.toml`).

## Roadmap (not yet built — natural next increments)

- Virtual frame try-on / PD self-measurement via webcam (WebAR), feeding
  straight into `Optical Prescription`
- Insurer API adapters behind `sync_pending_insurance_claims` (currently a
  documented extension point, not a live integration — no insurer was
  specified, so no fake integration was built)
- E-commerce channel sync for `Contact Lens Subscription` checkout
- WhatsApp Business API channel alongside the existing SMS Template engine

## License

MIT
