from odoo import models, fields, api


class TrainingCourse(models.Model):
    _name = 'training.course'
    _description = 'Training Course'

    name = fields.Char(string='Title', required=True)
    code = fields.Char(string='Course Code', required=True)
    description = fields.Text(string='Description')
    active = fields.Boolean(string='Active', default=True)
    seats = fields.Integer(string='Seats')
    start_date = fields.Date(string='Start Date')
    end_date = fields.Date(string='End Date')
    instructor_id = fields.Many2one('res.partner', string='Instructor')
    attendee_ids = fields.Many2many('res.partner', string='Attendees')

    state = fields.Selection([
        ('draft', 'Draft'),
        ('open', 'Open'),
        ('done', 'Done'),
        ('cancel', 'Cancelled'),
    ], default='draft', string='Status')

    @api.constrains('seats')
    def _check_seats(self):
        for record in self:
            if record.seats is not None and record.seats < 0:
                raise models.ValidationError('Seats must be zero or positive')

    def action_open(self):
        for record in self:
            record.state = 'open'

    def action_done(self):
        for record in self:
            record.state = 'done'

    def action_cancel(self):
        for record in self:
            record.state = 'cancel'
