from fastapi import FastAPI,Request
import uvicorn
from faststream.rabbit.fastapi import RabbitRouter


app = FastAPI()

router = RabbitRouter()

@router.post("/order")
async def make_order(name:str):
    await router.broker.publish(
        f"Новый заказ :{name}",
        queue="orders"
    )
    return{"status":"ok"}


@app.post("/")
async def dota22(request:Request):
    dota2 = await request.json()
    if dota2.get("map",{}).get("clock_time",0)%420>400:
        pass
    print(dota2)

    return {"status":"ok"}

app.include_router(router)

if __name__  == "__main__":
    uvicorn.run("Dota2:app",host = "127.0.0.1",port = 3000,reload=True)
