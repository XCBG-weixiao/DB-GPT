from dataclasses import dataclass

from Didata_serve.core import BaseServeConfig

APP_NAME = "{__template_app_name__all_lower__}"
SERVE_APP_NAME = "Didata_serve_{__template_app_name__all_lower__}"
SERVE_APP_NAME_HUMP = "Didata_serve_{__template_app_name__hump__}"
SERVE_CONFIG_KEY_PREFIX = "Didata_serve.{__template_app_name__all_lower__}."
SERVE_SERVICE_COMPONENT_NAME = f"{SERVE_APP_NAME}_service"
# Database table name
SERVER_APP_TABLE_NAME = "Didata_serve_{__template_app_name__all_lower__}"


@dataclass
class ServeConfig(BaseServeConfig):
    """Parameters for the serve command"""

    __type__ = APP_NAME

    # TODO: add your own parameters here
