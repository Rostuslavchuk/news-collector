from pydantic import ConfigDict, Field, BaseModel
# from datetime import datetime

class ChanelMessage(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    # channel_title: str = Field(alias="channelTitle")
    # date: datetime
    regions: list[str]
    notificationTypes: list[str]
    message: str = Field(alias="textPlain")

def parse_message(data: dict) -> ChanelMessage:
    return ChanelMessage.model_validate(data)
