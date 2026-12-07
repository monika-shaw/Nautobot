from nautobot.apps import NautobotAppConfig


class NautobotLifecycleDashboardConfig(NautobotAppConfig):
    name = "nautobot_lifecycle_dashboard"
    verbose_name = "Device Lifecycle Dashboard"
    description = "Custom dashboard for network device lifecycle management"
    version = "1.0.0"
    author = "Monika"
    base_url = "lifecycle-dashboard"
    home_view_name = "dashboard"


config = NautobotLifecycleDashboardConfig