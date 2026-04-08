from dataclasses import dataclass

from Didata.core.awel.flow import (
    TAGS_ORDER_HIGH,
    ResourceCategory,
    auto_register_resource,
)
from Didata.util.i18n_utils import _
from Didata_serve.core import BaseServeConfig

APP_NAME = "Didatas_hub"
SERVE_APP_NAME = "Didata_serve_Didatas_hub"
SERVE_APP_NAME_HUMP = "Didata_serve_DidatasHub"
SERVE_CONFIG_KEY_PREFIX = "Didata.serve.Didatas_hub."
SERVE_SERVICE_COMPONENT_NAME = f"{SERVE_APP_NAME}_service"
# Database table name
SERVER_APP_TABLE_NAME = SERVE_APP_NAME


@auto_register_resource(
    label=_("Hub Didatas Serve Configurations"),
    category=ResourceCategory.COMMON,
    tags={"order": TAGS_ORDER_HIGH},
    description=_("This configuration is for the hub Didatas serve module."),
    show_in_ui=False,
)
@dataclass
class ServeConfig(BaseServeConfig):
    """Parameters for the serve command"""

    __type__ = APP_NAME
