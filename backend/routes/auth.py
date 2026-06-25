from fastapi import APIRouter

router = APIRouter()

@router.post('/login')
async def login():
    # TODO: Do JWT auth
    return {'token': 'mock_token'}
