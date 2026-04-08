from dataclasses import dataclass

from Didata.core.awel.flow import (
    TAGS_ORDER_HIGH,
    ResourceCategory,
    auto_register_resource,
)
from Didata.util.i18n_utils import _
from Didata_serve.core import BaseServeConfig

APP_NAME = "datasource"
SERVE_APP_NAME = "Didata_datasource"
SERVE_APP_NAME_HUMP = "Didata_datasource"
SERVE_CONFIG_KEY_PREFIX = "Didata_datasource"
SERVE_SERVICE_COMPONENT_NAME = f"{SERVE_APP_NAME}_service"


@auto_register_resource(
    label=_("Datasource Serve Configurations"),
    category=ResourceCategory.COMMON,
    tags={"order": TAGS_ORDER_HIGH},
    description=_("This configuration is for the datasource serve module."),
    show_in_ui=False,
)
@dataclass
class ServeConfig(BaseServeConfig):
    """Parameters for the serve command"""

    __type__ = APP_NAME
