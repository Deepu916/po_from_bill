# # -*- coding: utf-8 -*-
from odoo import models


class AccountMove(models.Model):
    _inherit = "account.move"


    def action_create_po(self):
        """Action to create the purchase order."""
        po_lines = []
        for line in self.line_ids:
            if line.product_id:
                po_lines.append((0, 0, {
                    'product_id': line.product_id.id,
                    'price_unit': line.price_unit,
                    'product_qty':line.quantity,
                }))
        print(po_lines)
        if po_lines:
            order = self.env['purchase.order'].create({
                'partner_id':self.partner_id.id,
                'order_line': po_lines,
            })
            order.button_confirm()
            self.purchase_id = order.id
            print(self.purchase_id)
            for line in self.line_ids:
                for po_line in order.order_line:
                    line.purchase_line_id = po_line.id
        self.action_post()
