from fastapi import FastAPI,status,HTTPException,Path
import init_db
import data_handling
from models import Room,Team

init_db.create_tabels()

app = FastAPI(title="Escape Room Crud System")


@app.get('/rooms',status_code=status.HTTP_200_OK)
def get_all_rooms():
    try:
        return data_handling.get_all("rooms")
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"Internal Server Error:{e}")

@app.get('/teams',status_code=status.HTTP_200_OK)
def get_all_teams():
    try:
        return data_handling.get_all("teams")
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"Internal Server Error:{e}")

@app.get('/rooms/{room_id}/puzzles')
def get_all_puzzles():
    try:
        return data_handling.get_all("puzzles")
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"Internal Server Error:{e}")    

@app.get('/rooms/{room_id}',status_code=status.HTTP_200_OK)
def get_room_by_id(room_id:int = Path(gt=0)):
    try:
        res = data_handling.get_value_by_id(room_id,'rooms')
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"Internal server error:{e}")
    if not res:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="room not found.")
    return res

@app.get('/teams/{team_id}',status_code=status.HTTP_200_OK)
def get_room_by_id(team_id:int = Path(gt=0)):
    try:
        res = data_handling.get_value_by_id(team_id,'teams')
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"Internal server error:{e}")
    if not res:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="team not found.")
    return res

@app.post('/rooms',status_code=status.HTTP_201_CREATED)
def insert_new_room(room:Room):
    try:
        data_handling.insert(room,'rooms')
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"Internal Server Error:{e}")

@app.post('/teams')
def insert_new_team(team:Team):
    try:
        data_handling.insert(team,'teams')
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"Internal Server Error:{e}")
    
@app.put('/rooms/{room_id}',status_code=status.HTTP_200_OK)
def update_room(room_id:int,updated_room :Room):
    try:
        res = data_handling.update(room_id,updated_room,'rooms')
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"Internal server error:{e}")
    if not res:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="room not found.")


    
        

    




