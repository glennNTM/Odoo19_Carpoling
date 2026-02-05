from odoo import fields, models

class Carpooling(models.Model):
    _name = 'carpooling.carpooling'
    _description = 'Carpooling Model'

    name = fields.Char(string="Name")
    taken_seats = fields.Integer(string="Taken Seats")