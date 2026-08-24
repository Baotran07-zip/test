from fastapi import APIRouter, HTTPException

router = APIRouter(
    prefix="/campaigns",
    tags=["Campaigns"]
)


@router.get("/{campaign_id}")
def get_campaign(campaign_id: int):
    if campaign_id <= 0:
        raise HTTPException(
            status_code=400,
            detail="Mã chiến dịch không hợp lệ"
        )

    raise HTTPException(
        status_code=404,
        detail="Không tìm thấy chiến dịch"
    )