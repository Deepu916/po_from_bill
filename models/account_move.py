# -*- coding: utf-8 -*-
from odoo import models


class AccountMove(models.Model):
    _inherit = "account.move"


    def action_create_po(self):
        po = self.env['purchase.order']
        order_line = self.env['purchase.order.line']
        for move in self:
            order = po.create({'partner_id': self.partner_id.id, })

            for line in self.invoice_line_ids:
                if line.product_id:
                    order_line.create({
                        'order_id': order.id,
                        'product_id': line.product_id.id,
                        'price_unit': line.price_unit,
                    })
                line.purchase_line_id = order_line.id
            move.purchase_id = order.id
        order.button_confirm()
        # self.purchase_vendor_bill_id = order.id
        # self.action_post()
        print(order.id)
        print(self)

