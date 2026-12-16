# This is an EscapeRoom Crud Project 

---

## Tools

* **FastApi,Pydantic(BaseModel),Field,Path,Quary**
* **Python**
* **MYSQL**
* **DOCKER**
* **UI SWAGGER**
* **Windows PowerShell**

---
## MYSQL
---
### DataBase Schema(it was hard to create it...):
---

| *rooms* | *teams* | *puzzles* | *bookings* | *games* | *game_puzzles* |
| :---: | :---: | :---: | :---: | :---: | :---: | 
| id | id | id | id | id | id |
| name | name | room_id | room_id | booking_id | game_id |
| difficulty | players_count | question | team_id | status | puzzle_id |
| duration_minutes |  | answer | start_time | time_used | is_solved |
| max_players | | puzzle_type | status | hints_used | hint_used |
| is_active | | hint | | mistakes | | 
| | | | | solved_count | | 
| | | | | score | | 

---
## FastApi
---
### Project Room Routs:
---

* *POST / GET — /room*
* *GET / PUT / DELETE — /rooms/{room_id}* 
* *PATCH — /rooms/{room_id}/active*
* *POST / GET — /teams*
* *GET / PUT / DELETE — /teams/{team_id}* 
* *POST / GET — /rooms/{room_id}/puzzles*
* *PUT / DELETE — /puzzles/{puzzle_id}*
---

### Project Booking Routs:

---
* *POST — /bookings*
* *GET — /bookings*
* *GET — /bookings/{id}*
* *PATCH — /bookings/{id}/cancel*
---

### Project Game Routs:

---
* *POST — /bookings/{booking_id}/startTransaction*
* *POST — /games/{game_id}/puzzles/{puzzle_id}/answer*
* *POST — /games/{game_id}/puzzles/{puzzle_id}/hint*
* *POST — /games/{game_id}/finish*
* *GET — /leaderboard*
---

## Run The Project With:

```
clone https://github.com/simaon78i-sandbox/escapeRoomCrudFastApi.git

cd escapeRoomCrudFastApi

./runscript.ps1
```
### Watch for all the commands in [Run Script File](https://github.com/simaon78i-sandbox/escapeRoomCrudFastApi/blob/master/runscript.ps1)
---
## Authos: Shimon Ifrach. This project is under MIT LICENCE


