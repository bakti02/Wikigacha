from fastapi import APIRouter

router = APIRouter(prefix='/auth', tags=['auth'])


@router.post('/login')
def login_stub():
    return {'access_token': 'dev-token', 'token_type': 'bearer'}
