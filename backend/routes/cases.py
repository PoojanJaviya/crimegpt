from fastapi import APIRouter
from typing import List
from models.case import CaseCreate

router = APIRouter()

@router.post('/create')
async def create_case(case_in: CaseCreate):
    # TODO: Persist to MongoDB
    return {'case_id': 'mock_id'}
