from fastapi import FastAPI,Request
from data import init_db
from server import room_routs,booking_routs,game_routs

init_db.create_tabels()

app = FastAPI(title="Escape Room Crud System")

app.include_router(room_routs.router)
app.include_router(booking_routs.router)

@app.middleware('http')
async def middlware_logg(request:Request, call_next):
    response = await call_next(request)
    print(f"{request.method}:{request.url.path}->{response.status_code}")
    return response

   
