from datetime import timedelta

DOMAIN = "week_in_review"
DEFAULT_SCAN_INTERVAL = timedelta(hours=6)
DEFAULT_MIN_CHANGES = 3
DEFAULT_EXCLUDE_DOMAINS = ["automation", "button", "event", "image", "input_button", "scene", "sensor", "sun", "update"]
CONF_SCAN_INTERVAL = "scan_interval"
CONF_MIN_CHANGES = "min_changes"
CONF_EXCLUDE_DOMAINS = "exclude_domains"
