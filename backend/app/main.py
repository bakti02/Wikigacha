from fastapi import FastAPI

from app.api.endpoints import auth, gacha, battle, collection, ads

app = FastAPI(title='WikiGacha API')

app.include_router(auth.router, prefix='/api')
app.include_router(gacha.router, prefix='/api')
app.include_router(battle.router, prefix='/api')
app.include_router(collection.router, prefix='/api')
app.include_router(ads.router, prefix='/api')


@app.get('/health')
def health():
    return {'status': 'ok'}
