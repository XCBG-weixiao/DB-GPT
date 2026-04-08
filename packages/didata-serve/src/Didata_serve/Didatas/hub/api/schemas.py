# Define your Pydantic schemas here
from typing import Any, Dict, Optional

from Didata._private.pydantic import BaseModel, ConfigDict, Field, model_to_dict

from ..config import SERVE_APP_NAME_HUMP


class ServeRequest(BaseModel):
    """DidatasHub request model"""

    id: Optional[int] = Field(None, description="id")
    name: Optional[str] = Field(None, description="Didatas name")
    type: Optional[str] = Field(None, description="Didatas type")
    version: Optional[str] = Field(None, description="Didatas version")
    description: Optional[str] = Field(None, description="Didatas description")
    author: Optional[str] = Field(None, description="Didatas author")
    email: Optional[str] = Field(None, description="Didatas email")
    storage_channel: Optional[str] = Field(None, description="Didatas storage channel")
    storage_url: Optional[str] = Field(None, description="Didatas storage url")
    download_param: Optional[str] = Field(None, description="Didatas download param")
    installed: Optional[int] = Field(None, description="Didatas installed")

    model_config = ConfigDict(title=f"ServeRequest for {SERVE_APP_NAME_HUMP}")

    def to_dict(self, **kwargs) -> Dict[str, Any]:
        """Convert the model to a dictionary"""
        return model_to_dict(self, **kwargs)


class ServerResponse(ServeRequest):
    gmt_created: Optional[str] = Field(None, description="Didatas create time")
    gmt_modified: Optional[str] = Field(None, description="Didatas upload time")
