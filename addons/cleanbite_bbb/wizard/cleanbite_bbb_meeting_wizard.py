from odoo import fields, models


class CleanbiteBbbMeetingWizard(models.TransientModel):
    _name = "cleanbite.bbb.meeting.wizard"
    _description = "Create CleanBite BBB meeting (demo)"

    event_id = fields.Many2one("calendar.event", required=True)
    invite_by_email = fields.Boolean(
        string="Prepare invitation note in Chatter",
        help="This demo posts an invitation note to the Odoo record. It does not send an email.",
        default=True,
    )
    welcome_message = fields.Char(default="Welcome to your CleanBite consultation. Your dietitian will admit you shortly.")

    def action_create_meeting(self):
        self.ensure_one()
        self.event_id.action_cleanbite_create_bbb_meeting()
        if self.invite_by_email and self.event_id.cleanbite_client_email:
            # Demo: post a message in chatter instead of sending real email.
            try:
                self.event_id.message_post(body=f"Demo invite prepared for {self.event_id.cleanbite_client_email}. Welcome: {self.welcome_message}")
            except Exception:
                pass
        return {"type": "ir.actions.act_window_close"}
