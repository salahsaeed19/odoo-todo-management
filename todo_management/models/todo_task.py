from odoo import models, fields, api


class TodoTask(models.Model):
    _name = 'todo.task'
    _description = 'To-Do Task'
    _inherit = ['mail.thread', 'mail.activity.mixin']

    name = fields.Char(string='Task Name', required=True, tracking=True)
    assign_to = fields.Many2one('res.partner', string='Assign To')
    description = fields.Text(string='Description')
    due_date = fields.Date(string='Due Date')
    status = fields.Selection([
        ('new', 'New'),
        ('in_progress', 'In Progress'),
        ('completed', 'Completed')
    ], string='Status', default='new', tracking=True)


    def action_set_new(self):
        for rec in self:
            rec.status = 'new'

    
    def action_set_in_progress(self):
        for rec in self:
            rec.status = 'in_progress'


    def action_set_completed(self):
        for rec in self:
            rec.status = 'completed'