from fastapi import APIRouter
from app.processor.dto.summary import SummaryRequest, SummaryResponse
from app.processor.processor import get_video_sum

router = APIRouter(
    prefix="/api/videos",
    tags=["videos"],
)

@router.post("/summary")
async def get_video_summary(request: SummaryRequest) -> SummaryResponse:
    return await get_video_sum(request.youtube_url);