erpnext.pos.PointOfSale = neotec_optics.addons.extend_pos(erpnext.pos.PointOfSale);
POSCart = neotec_optics.addons.extend_cart(POSCart);
POSItems = neotec_optics.addons.extend_items(POSItems);
Payment = neotec_optics.addons.extend_payment(Payment);

// from erpnext/public/js/controllers/transaction.js
erpnext.show_serial_batch_selector = function (
  frm,
  d,
  callback,
  on_close,
  show_dialog
) {
  frappe.require('assets/erpnext/js/utils/serial_no_batch_selector.js', function () {
    erpnext.SerialNoBatchSelector = erpnext.SerialNoBatchSelector.extend(
      neotec_optics.scripts.serial_no_batch_selector
    );
    new erpnext.SerialNoBatchSelector(
      {
        frm: frm,
        item: d,
        warehouse_details: {
          type: 'Warehouse',
          name: d.warehouse,
        },
        callback: callback,
        on_close: on_close,
      },
      show_dialog
    );
  });
};
