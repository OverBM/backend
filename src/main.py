import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from apis.personas import router as personas_router
import uvicorn

app = FastAPI(title='Personas CRUD', version='1.0.0')

origins = ['http://localhost:4200']
allowed = os.environ.get('ALLOWED_ORIGINS')
if allowed:
    origins.extend([o.strip() for o in allowed.split(',') if o.strip()])

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_methods=['*'],
    allow_headers=['*'],
)

app.include_router(personas_router)

if __name__ == '__main__':
    reload = os.environ.get('DEV', '').lower() in ('1', 'true', 'yes')
    uvicorn.run(app, host='0.0.0.0', port=8000, reload=reload)
