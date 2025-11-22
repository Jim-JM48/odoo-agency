from odoo import models,fields

class Airliner(models.Model):
	_name = "agency.airliner"

	name = fields.Char(required=True)
	number = fields.Integer()
	services = fields.Many2many("product.template",domain=[('detailed_type','=','service')])
	flights = fields.One2many("product.template","airline")

class Locations(models.Model):
	_name = "agency.location"

	name = fields.Char()
	lat = fields.Char()
	lng = fields.Char()


class Passenger(models.Model):
	_inherit = "res.partner"

	passport_num = fields.Char()
	last_flight = fields.Many2one("product.template")
	bookings = fields.One2many("sale.order","partner_id")

class Flight(models.Model):
	_inherit = "product.template"

	from_loc = fields.Many2one("agency.location")
	to_loc = fields.Many2one("agency.location")
	dep_time = fields.Datetime()
	land_time = fields.Datetime()
	total_flight_time = fields.Float()
	airline = fields.Many2one("agency.airliner")


class Booking(models.Model):
	_inherit = "sale.order"

	airline = fields.Many2one("agency.airliner")


