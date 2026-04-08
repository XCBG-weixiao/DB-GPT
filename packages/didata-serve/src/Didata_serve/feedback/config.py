from dataclasses import dataclass

from Didata.core.awel.flow import (
    TAGS_ORDER_HIGH,
    ResourceCategory,
    auto_register_resource,
)
from Didata.util.i18n_utils import _
from Didata_serve.core import BaseServeConfig

APP_NAME = "feedback"
SERVE_APP_NAME = "Didata_serve_feedback"
SERVE_APP_NAME_HUMP = "Didata_serve_Feedback"
SERVE_CONFIG_KEY_PREFIX = "Didata.serve.feedback."
SERVE_SERVICE_COMPONENT_NAME = f"{SERVE_APP_NAME}_service"
# Database table name
SERVER_APP_TABLE_NAME = "Didata_serve_feedback"


@auto_register_resource(
    label=_("Feedback Serve Configurations"),
    category=ResourceCategory.COMMON,
    tags={"order": TAGS_ORDER_HIGH},
    description=_("This configuration is for the feedback serve module."),
    show_in_ui=False,
)
@dataclass
class ServeConfig(BaseServeConfig):
    """Parameters for the serve command"""

    __type__ = APP_NAME
