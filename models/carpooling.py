from odoo import fields, models

class Carpooling(models.Model):
    _name = 'carpooling.carpooling'
    _description = 'Carpooling Model'

    name = fields.Char(string="Name")
    taken_seats = fields.Integer(string="Taken Seats")
    departure_time = fields.Float(string="Departure time")
    departure_date = fields.Date(string="Departure date")
    note = fields.Text('Note')
    is_free = fields.Boolean('Est-disponible')
    state = fields.Selection(selection=[
        ('new','New'),
        ('available', 'Has seats available'),
        ('full', 'Full')
    ], default= 'new')

    def increment_departure_time(self):
        for rec in self:
            rec.departure_time += 1