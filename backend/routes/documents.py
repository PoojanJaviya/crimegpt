from fastapi import APIRouter
from typing import Dict

router = APIRouter()

@router.post('/generate')
async def generate_document(request: Dict):
    # TODO: Call doc_service.generate_doc(...)
    return {'file_path': '/docs/mocked.docx'}
