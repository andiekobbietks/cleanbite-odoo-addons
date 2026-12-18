import hashlib
import os
import urllib.parse
import urllib.request
import time
import xml.etree.ElementTree as ET

from odoo import api, fields, models


class CalendarEvent(models.Model):
    _inherit = "calendar.event"

    cleanbite_client_name = fields.Char(string="Client name (synthetic)")
    cleanbite_client_email = fields.Char(string="Client email (synthetic)")
    cleanbite_client_phone = fields.Char(string="Client phone (synthetic)")
    cleanbite_health_goal = fields.Char(string="Primary health goal (synthetic)")
    cleanbite_meeting_status = fields.Selection(
        [
            ("none", "No room"),
            ("ready", "Room ready"),
            ("done", "Completed"),
        ],
        default="none",
        string="BBB meeting status",
    )
    cleanbite_bbb_meeting_id = fields.Char(string="BBB meeting ID")
    cleanbite_bbb_moderator_link = fields.Char(string="Moderator join link")
    cleanbite_bbb_attendee_link = fields.Char(string="Attendee join link")
    cleanbite_followup_note = fields.Text(string="Follow-up note (synthetic)")

    def _cleanbite_bbb_base(self):
        base = self.env["ir.config_parameter"].sudo().get_param("cleanbite_bbb.url", "http://127.0.0.1:8765/bigbluebutton/")
        return base.rstrip("/") + "/"

    def _cleanbite_bbb_public_base(self):
        # Codespaces exposes forwarded ports through a public HTTPS hostname.
        # Keep API calls on localhost, but give browser users reachable join links.
        configured = self.env["ir.config_parameter"].sudo().get_param("cleanbite_bbb.public_url")
        if configured:
            return configured.rstrip("/") + "/"
        codespace = os.environ.get("CODESPACE_NAME")
        forwarding_domain = os.environ.get("GITHUB_CODESPACES_PORT_FORWARDING_DOMAIN")
        if codespace and forwarding_domain:
            return f"https://{codespace}-8765.{forwarding_domain}/bigbluebutton/"
        return self._cleanbite_bbb_base()

    def _cleanbite_checksum(self, action, params):
        # Demo checksum (fake). Real BBB uses shared secret + query string.
        secret = self.env["ir.config_parameter"].sudo().get_param("cleanbite_bbb.secret", "demo-secret")
        query = urllib.parse.urlencode(params)
        return hashlib.sha1(f"{action}{query}{secret}".encode()).hexdigest()

    def action_cleanbite_create_bbb_meeting(self):
        for rec in self:
            meeting_id = rec.cleanbite_bbb_meeting_id or f"cleanbite-{rec.id or 'new'}-{int(time.time())}"
            params = {
                "name": rec.name or "CleanBite consultation",
                "meetingID": meeting_id,
                "attendeePW": "cb-attend-4291",
                "moderatorPW": "cb-mod-8830",
            }
            checksum = rec._cleanbite_checksum("create", params)
            params["checksum"] = checksum
            base = rec._cleanbite_bbb_base()
            public_base = rec._cleanbite_bbb_public_base()
            url = base + "api/create?" + urllib.parse.urlencode(params)
            # Call fake/real BBB endpoint. If unreachable, still create local links for demo.
            try:
                with urllib.request.urlopen(url, timeout=5) as resp:
                    body = resp.read().decode("utf-8", errors="ignore")
                    root = ET.fromstring(body)
                    rc = (root.findtext("returncode") or "").strip()
                    if rc and rc != "SUCCESS":
                        # keep going for demo, but store status
                        pass
            except Exception:
                pass

            mod_params = {"meetingID": meeting_id, "fullName": self.env.user.name or "Dietitian", "password": "cb-mod-8830", "role": "moderator"}
            mod_params["checksum"] = rec._cleanbite_checksum("join", mod_params)
            att_params = {"meetingID": meeting_id, "fullName": rec.cleanbite_client_name or "Client", "password": "cb-attend-4291", "role": "attendee"}
            att_params["checksum"] = rec._cleanbite_checksum("join", att_params)
            rec.write({
                "cleanbite_bbb_meeting_id": meeting_id,
                "cleanbite_bbb_moderator_link": public_base + "api/join?" + urllib.parse.urlencode(mod_params),
                "cleanbite_bbb_attendee_link": public_base + "api/join?" + urllib.parse.urlencode(att_params),
                "cleanbite_meeting_status": "ready",
            })
        return True

    def action_cleanbite_mark_done(self):
        self.write({"cleanbite_meeting_status": "done"})
        return True
