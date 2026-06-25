from fastapi import APIRouter
from services.claude_service import suggest_sections

router = APIRouter()

@router.post('/suggest-sections')
async def suggest_sections_endpoint(narrative: str):
    # TODO: Invoke claude_service.suggest_sections()
    return {
        'bns_sections': [],
        'bnss_sections': [],
        'recommended_judgments': [],
        'severity': 'Non-bailable'
    }
