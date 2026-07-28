from fastapi import FastAPI
from students import router
app=FastAPI()
app.include_router(router)

