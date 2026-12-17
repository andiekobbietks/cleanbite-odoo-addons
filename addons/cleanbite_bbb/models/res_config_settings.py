from odoo import fields, models


class ResConfigSettings(models.TransientModel):
    _inherit = "res.config.settings"

    cleanbite_bbb_url = fields.Char(
        string="BBB Server URL",
        config_parameter="cleanbite_bbb.url",
        default="http://127.0.0.1:8765/bigbluebutton/",
    )
    cleanbite_bbb_secret = fields.Char(
        string="BBB Shared Secret",
        config_parameter="cleanbite_bbb.secret",
        password=True,
    )
