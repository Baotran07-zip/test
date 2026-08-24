from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models.users import Users
from app.models.campaigns import Campaign, CampaignMember
from app.schemas.campaigns import CampaignCreate, CampaignResponse
from app.dependencies.auth import get_current_user


router = APIRouter(
    prefix="/campaigns",
    tags=["Campaigns"]
)


@router.post("", response_model=CampaignResponse)
def create_campaign(
    campaign: CampaignCreate,
    db: Session = Depends(get_db),
    current_user: Users = Depends(get_current_user)
):
    new_campaign = Campaign(
        name=campaign.name,
        description=campaign.description,
        owner_id=current_user.id
    )

    db.add(new_campaign)
    db.commit()
    db.refresh(new_campaign)

    new_member = CampaignMember(
        campaign_id=new_campaign.id,
        users_id=current_user.id,
        role="OWNER"
    )

    db.add(new_member)
    db.commit()

    return new_campaign