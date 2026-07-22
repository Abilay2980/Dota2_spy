from fastapi import FastAPI,Request
import uvicorn
from faststream.rabbit.fastapi import RabbitRouter
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app:Fastapi):
    async with router.lifespan_context(app):
        yield

app = FastAPI(lifespan=lifespan)

router = RabbitRouter()

rune_alert_sent = False
lotus_alert_sent = False

@app.post("/")
async def dota22(request:Request):
    global rune_alert_sent
    global lotus_alert_sent
    dota2 = await request.json()
    clock = dota2.get("map",{}).get("clock_time",0)
    remainder = clock%420
    remainder2 = clock%180

    if remainder>390 and not rune_alert_sent:
        await router.broker.publish(
            f"Иди за виздомом",
            queue="timings")
        rune_alert_sent = True
    elif remainder <= 390 and rune_alert_sent:
        rune_alert_sent = False

    if remainder2>150 and not lotus_alert_sent:
        await router.broker.publish(
            f"Запушь лайн для лотуса",
            queue="timings")
        lotus_alert_sent = True
    elif remainder2 <= 150 and lotus_alert_sent:
        lotus_alert_sent = False
   
    
    return{"status":"ok"}



app.include_router(router)

if __name__  == "__main__":
    uvicorn.run("Dota2:app",host = "127.0.0.1",port = 3000,reload=True)
