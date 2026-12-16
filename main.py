from fastapi import FastAPI,status,HTTPException,Path,Request
import init_db
import data_handling
from models import Room,Team,Puzzle

init_db.create_tabels()

app = FastAPI(title="Escape Room Crud System")

# @app.middleware('http')
# def middlware_logg(request:Request, call_next):
#     ...
    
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
    
@app.post('/rooms/{room_id}/puzzles')
def insert_new_puzzle(puzzle:Puzzle,room_id:int = Path(gt=0)):
    try:
        res = data_handling.get_value_by_id(room_id,'rooms')
        if not res:
            raise HTTPException(status_code = status.HTTP_404_NOT_FOUND,detail = f"Room id {room_id} is not found.")
        data_handling.insert(puzzle,'puzzles',room_id)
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

    
@app.put('/rooms/{team_id}',status_code=status.HTTP_200_OK)
def update_team(team_id:int,updated_team :Team):
    try:
        res = data_handling.update(team_id,updated_team,'teams')
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"Internal server error:{e}")
    if not res:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="team not found.")

    
@app.put('/rooms/{puzzle_id}',status_code=status.HTTP_200_OK)
def update_room(puzzle_id:int,updated_puzzle :Puzzle):
    try:
        res = data_handling.update(puzzle_id,updated_puzzle,'puzzles')
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"Internal server error:{e}")
    if not res:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="puzzle not found.")
     
@app.delete('/rooms/{room_id}',status_code=status.HTTP_200_OK)
def delete_room(room_id:int = Path(gt=0)):
    try:
        res = data_handling.delete(room_id,'rooms')
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"Internal server error:{e}") 
    if not res:
        raise HTTPException(status_code = status.HTTP_400_BAD_REQUEST,detail="cannot delete room with active bookings.")
    elif res == -1:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND,detail = "room not found")

@app.delete('/teams/{team_id}')   
def delete_teams(team_id:int=Path(gt=0)):
    try:
        res = data_handling.delete(team_id,'teams')
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"Internal server error:{e}") 
    if res == -1:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND,detail = "team not found")
    
@app.delete('/puzzles/{puzzle_id}')   
def delete_teams(puzzle_id:int=Path(gt=0)):
    try:
        res = data_handling.delete(puzzle_id,'puzzles')
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"Internal server error:{e}") 
    if res == -1:
        raise HTTPException(status_code = status.HTTP_404_NOT_FOUND,detail = "puzzles not found")
    
@app.patch('/rooms/{room_id}/active')
def patch_room_activation(room_id:int):
    try:
        data_handling.patch(room_id,'rooms','active')
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,detail=f"Internal server error:{e}") 

    


    
        

    




