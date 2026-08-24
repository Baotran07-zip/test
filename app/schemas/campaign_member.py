from pydantic import BaseModel, ConfigDict
from datetime import datetime


class CampaignMemberBase(BaseModel):
    role: str


class CampaignMemberCreate(CampaignMemberBase):
    campaign_id: int
    users_id: int


class CampaignMemberUpdate(CampaignMemberBase):
    pass


class CampaignMemberResponse(CampaignMemberBase):
    campaign_id: int
    users_id: int
    joined_at: datetime

    model_config = ConfigDict(from_attributes=True)