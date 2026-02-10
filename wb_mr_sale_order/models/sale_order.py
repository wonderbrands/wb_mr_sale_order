from odoo import models, fields

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    data_mr_wms = fields.Selection([
        ('S', 'S'),
        ('N', 'N')
    ], string='¿M&R en WMS?', default=False, help="Seleccione si aplica para M&R en el sistema WMS", copy=False)