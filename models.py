from enum import Enum
from  pydantic import BaseModel,Field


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
    puzzle_type:str = Enum('text','number')
    hint:str = Field(min_length=1,pattern=r"/S") 