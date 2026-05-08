# # -*- coding: utf-8 -*-
"""Account move model"""
from odoo import models
from odoo.exceptions import UserError


class AccountMove(models.Model):
    """Account move """
    _inherit = "account.move"


    def action_create_po(self):
        """Action to create the purchase order."""
        if self.move_type != 'in_invoice':
            raise UserError('Purchase order must be created for Bill')
        order = self.env['purchase.order'].create({
            'partner_id': self.partner_id.id,
        })
        for line in self.invoice_line_ids:
            po_lines = self.env['purchase.order.line'].create({
                'order_id': order.id,
                'product_id': line.product_id.id,
                'price_unit': line.price_unit,
                'product_qty': line.quantity,
            })
            line.purchase_line_id = po_lines.id
        order.button_confirm()
        self.purchase_id = order.id
        self.action_post()
