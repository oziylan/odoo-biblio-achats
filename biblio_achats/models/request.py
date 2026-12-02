from odoo import fields, models
from odoo.exceptions import AccessError


class BiblioPurchaseRequest(models.Model):
    _name = 'biblio.purchase.request'
    _description = "Demande d'achat de livre"
    _order = 'date desc, id desc'

    name = fields.Char('Livre demandé', required=True)
    reason = fields.Char('Pourquoi ce livre ?')
    price = fields.Float('Prix estimé')
    librarian_id = fields.Many2one('res.users', string='Bibliothécaire', default=lambda self: self.env.user)
    date = fields.Date('Date', default=fields.Date.context_today)
    state = fields.Selection([
        ('draft', 'Brouillon'),
        ('submitted', 'Envoyée'),
        ('review', 'À valider'),
        ('done', 'Commandée'),
    ], string='État', default='draft', required=True, readonly=True)
    notes = fields.Text('Notes')

    # envoie la demande
    def action_submit(self):
        self.write({'state': 'submitted'})

    # la demande doit être validée par un responsable
    def action_order(self):
        self.write({'state': 'review'})

    # vérifie si l'utilisateur est responsable avant de valider
    def action_done(self):
        if not self.env.user.has_group('biblio_achats.group_purchase_manager'):
            raise AccessError("Seul un responsable peut valider une demande.")
        self.write({'state': 'done'})
