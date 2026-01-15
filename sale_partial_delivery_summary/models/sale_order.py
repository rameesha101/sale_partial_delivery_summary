from odoo import models, fields, api

class SaleOrderLine(models.Model):
    _inherit = 'sale.order.line'


    delivered_qty = fields.Float(
        string='Delivered Quantity',
        compute='_compute_delivered_qty',
        store=True)
    
    remaining_qty = fields.Float(
        string='Remaining Quantity',
        compute='_compute_remaining_qty',
        store=True)
    

    @api.depends('move_ids.state', 'move_ids.quantity')
    def _compute_delivered_qty(self):
        for line in self:
            delivered = 0.0
            for move in line.move_ids:
                if move.state == 'done':
                    delivered += move.quantity
            line.delivered_qty = delivered

    
    @api.depends('product_uom_qty', 'delivered_qty')
    def _compute_remaining_qty(self):
        for line in self:
            line.remaining_qty = line.product_uom_qty - line.delivered_qty       #Remaining = Ordered − Delivered


class SaleOrder(models.Model):
    _inherit = 'sale.order'


    delivery_status = fields.Selection(
        [('not_delivered', 'Not Delivered'),
         ('partial', 'Partially Delivered'),
         ('done', 'Fully Delivered')],
        compute='_compute_delivery_status',
        store=True
    )

    @api.depends('order_line.delivered_qty', 'order_line.product_uom_qty')
    def _compute_delivery_status(self):
        for order in self:
            if all(line.remaining_qty == 0 for line in order.order_line):
                order.delivery_status = 'done'
            elif any(line.delivered_qty > 0 for line in order.order_line):
                order.delivery_status = 'partial'
            else:
                order.delivery_status = 'not_delivered'


    def action_view_pending_delivery_items(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name': 'Pending Delivery Items',
            'res_model': 'sale.order.line',
            'view_mode': 'list,form',
            'domain': [('order_id', '=', self.id), ('remaining_qty', '>', 0)],
        }