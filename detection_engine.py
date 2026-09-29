from collections import defaultdict
from datetime import datetime, timedelta

class DetectionEngine:
    def __init__(self):
        self.events = []
        self.alerts = []
        self.alerted_ips = defaultdict(dict)

    def process_event(self, event):
        self.events.append(event)
        cutoff = datetime.now() - timedelta(seconds = 300)
        self.events = [
            e for e in self.events
            if datetime.fromisoformat(e['timestamp']) >= cutoff
        ]

        new_alerts = self.run_detection_rules(event)
        self.alerts.extend(new_alerts)
        return new_alerts

    def run_detection_rules(self, event):
        alerts = []
        alert = self.check_brute_force(event)
        if alert:
            alerts.append(alert)
        alert = self._check_port_scan(event)
        if alert:
            alerts.append(alert)
        alert = self.check_privilege_escalation(event)
        if alert:
            alerts.append(alert)
        return alerts

    def check_brute_force_events(self, event):
    # trigger on failed ssh logins
    if event["event_type"] =! "ssh_failed"
        return none
    ip = event["source_ip"]





