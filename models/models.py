from  pydantic import BaseModel,Field
from datetime import datetime

class Room(BaseModel):
    name : str = Field(min_length=1,pattern=r"\S")
    difficulty : str
    duration_minutes : int = Field(gt = 0)
    max_players : int = Field(ge=2)
    
class Team(BaseModel):
    name : str = Field(min_length=1,pattern=r"\S")
    players_count : int = Field(gt=0)
    
class Puzzle(BaseModel):
    question:str = Field(min_length=1,pattern=r"/S")
    answer:str = Field(min_length=1,pattern=r"/S")
    puzzle_type:str = 'text' or 'number'
    hint:str = Field(min_length=1,pattern=r"/S") 

class Booking(BaseModel):
    id : int = Field(gt=0)
    room_id : int = Field(gt=0)
    team_id : int = Field(gt=0)
    start_time: datetime
    status : str = 'OPEN' or 'CANCELLED' or 'COMPLETED'
    