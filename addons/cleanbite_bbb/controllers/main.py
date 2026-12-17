from odoo import http
from odoo.http import request


class CleanbiteTooltipDemo(http.Controller):
    """Live demo page proving the tooltip overlay inside real Odoo."""

    @http.route("/cleanbite/tooltip-demo", type="http", auth="user", website=False)
    def tooltip_demo(self, **kw):
        return request.render("cleanbite_bbb.tooltip_demo", {})
