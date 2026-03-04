"""Demo Story Mode API."""

from fastapi import APIRouter

router = APIRouter(prefix="/api/demo", tags=["demo"])


@router.get("/stages")
async def get_stages():
    """All demo story stages."""
    from app.services.demo_story import get_demo_stages
    return get_demo_stages()


@router.get("/stages/{stage_id}")
async def get_stage(stage_id: int):
    """Single stage with full detail."""
    from app.services.demo_story import get_demo_stage
    return get_demo_stage(stage_id)


@router.get("/kpi-comparison")
async def get_kpi_comparison():
    """Before vs After KPI comparison."""
    from app.services.demo_story import get_demo_kpi_comparison
    return get_demo_kpi_comparison()


@router.post("/advance/{current_stage}")
async def advance(current_stage: int):
    """Advance demo to next stage."""
    from app.services.demo_story import advance_demo
    return advance_demo(current_stage)


@router.get("/profile")
async def get_demo_profile():
    """Ravi's retailer profile."""
    from app.services.demo_story import get_demo_profile
    return get_demo_profile()
