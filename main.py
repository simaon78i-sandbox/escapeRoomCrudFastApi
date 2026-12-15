from fastapi import FastAPI
import init_db

init_db.create_tabels()
app = FastAPI(title="Escape Room Crud System")
