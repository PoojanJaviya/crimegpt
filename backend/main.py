from fastapi import FastAPI
from routes import cases, documents, ai, auth

app = FastAPI(title='CrimeGPT API')

app.include_router(cases.router, prefix='/api/cases', tags=['cases'])
app.include_router(documents.router, prefix='/api/documents', tags=['documents'])
app.include_router(ai.router, prefix='/api/ai', tags=['ai'])
app.include_router(auth.router, prefix='/api/auth', tags=['auth'])

@app.get('/health')
async def health():
    return {'status': 'ok'}
