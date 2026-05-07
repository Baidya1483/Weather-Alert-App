from dataclasses import dataclass

@dataclass
class AlertRule:
    code: str
    label: str
    condition: callable
    severity: str # 'info', 'warn', 'critical' [cite: 349]

# Industry-standard thresholds for Kolkata's climate [cite: 350-359]
DEFAULT_RULES = [
    AlertRule("HEAT_WAVE", "Extreme Heat (≥40°C)", lambda d: d >= 40, "critical"),
    AlertRule("RAIN_ALERT", "Heavy Rain Likely (≥60%)", lambda p: p >= 60, "warn"),
    AlertRule("HUMID_DISCOMFORT", "High Humidity (≥85%)", lambda h: h >= 85, "info")
]

def evaluate_alerts(current_temp, rain_prob, humidity):
    """Checks current conditions against defined rules [cite: 370-373]."""
    active_alerts = []
    if DEFAULT_RULES[0].condition(current_temp):
        active_alerts.append(DEFAULT_RULES[0])
    if DEFAULT_RULES[1].condition(rain_prob):
        active_alerts.append(DEFAULT_RULES[1])
    if DEFAULT_RULES[2].condition(humidity):
        active_alerts.append(DEFAULT_RULES[2])
    return active_alerts