from fastapi import FastAPI,Request
import uvicorn

app = FastAPI()


@app.post("/")
async def dota22(request:Request):
    dota2 = await request.json()
    if dota2.get("map",{}).get("clock_time",0)%420>400:
        pass
    print(dota2)

    return {"status":"ok"}



if __name__  == "__main__":
    uvicorn.run("Dota2:app",host = "0.0.0.0",port = 3000)

#  В ПАПКУ C:\Program Files (x86)\Steam\steamapps\common\dota 2 beta\game\dota\cfg\gamestate_integration
#     "Dota 2 Integration"
# {
#     "uri"               "http://127.0.0.1:3000/"
#     "timeout"           "5.0"
#     "buffer"            "0.1"
#     "throttle"          "0.1"
#     "heartbeat"         "30.0"
#     "data"
#     {
#         "buildings"     "1"
#         "provider"      "1"
#         "map"           "1"
#         "player"        "1"
#         "hero"          "1"
#         "abilities"     "1"
#         "items"         "1"
#         "draft"         "1"
#         "wearables"     "1"
#     }
# }
