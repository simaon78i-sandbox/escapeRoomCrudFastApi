from mysql.connector import connect, cursor
from models import Room,Team,Puzzle

def get_connection_and_cursor():
    connection = connect(
        host = '127.0.0.1',
        port = '3306',
        user = 'root',
        database = 'escape_room_db')
    return connection,connection.cursor(dictionary=True)
    
def get_all(table_name:str):
    sql_quary = f"select * from {table_name};" 
    connection,cursor = get_connection_and_cursor()
    try:
        cursor.execute(sql_quary)
        return cursor.fetchall()
    finally:
        cursor.close()

def insert(value:Room|Team|Puzzle,table_name:str):
    sql_quary = f""" insert into {table_name} {str(tuple(value.model_dump().keys()))} values """
    sql_quary+='('
    for _ in range(len(value.model_dump())):
        sql_quary+= "%s,"
    sql_quary[-1] = ')'
    sql_quary+=';'
    connection,cursor = get_connection_and_cursor()
    try:
        cursor.execute(sql_quary,tuple(value.model_dump().values()))
        connection.commit()
    finally:
        cursor.close()

def get_value_by_id(val_id:int,table_name:str):
    sql_quary = f"select * from {table_name} where id = %s;"
    connection,cursor = get_connection_and_cursor()
    try:
        cursor.execute(sql_quary,(val_id,))
        return cursor.fetchall()
    finally:
        cursor.close()
        
def update(val_id:int,updated_val:Room|Team,table_name:str):
    res = get_value_by_id(val_id)
    if not res:
        return res
    sql_quary  = f"update {table_name} set "+"=%s,".join(updated_val.model_dump().keys())
    sql_quary = sql_quary[:len(sql_quary)-1]
    sql_quary+='where id = %s;'
    connection, cursor = get_connection_and_cursor()
    values_tpl = tuple(updated_val.model_dump().values())
    values_tpl += (val_id,)
    try:
        connection,cursor = get_connection_and_cursor()
        cursor.execute(sql_quary,values_tpl)
    finally:
        cursor.close()
        
        
        
    
    
        
        


        
        
    