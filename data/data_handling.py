from mysql.connector import connect
from models.models import Room,Team,Puzzle,Booking
import datetime

def get_connection_and_cursor():
    connection = connect(
        host = '127.0.0.1',
        port = '3306',
        user = 'root',
        database = 'escape_room_db')
    cursor = connection.cursor(dictionary=True)
    return connection,cursor
    
def get_all(table_name:str):
    sql_quary = f"select * from {table_name};" 
    connection,cursor = get_connection_and_cursor()
    try:
        cursor.execute(sql_quary)
        return cursor.fetchall()
    finally:
        cursor.close()

def insert(value:Room|Team|Puzzle|Booking,table_name:str,room_id :int | None = None):
    keys_tpl = tuple(value.model_dump().keys())
    length = len(value.model_dump())
    values_tpl = tuple(value.model_dump().values())
    if room_id:
        keys_tpl = ("room_id",)+keys_tpl
        length+=1
        values_tpl = (room_id,)+values_tpl
    sql_quary = f" insert into {table_name} {'('+','.join(keys_tpl)+')'} values "
    sql_quary+='('
    for _ in range(length):
        sql_quary+= "%s,"
    sql_quary = sql_quary[:len(sql_quary)-1]
    sql_quary += ')'
    sql_quary+=';'
    connection,cursor = get_connection_and_cursor()
    try:
        cursor.execute(sql_quary,values_tpl)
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
    res = get_value_by_id(val_id,table_name)
    if not res:
        return res
    sql_quary  = f"update {table_name} set "+"=%s,".join(updated_val.model_dump().keys())+'=%s'
    sql_quary+=' where id = %s;'
    connection, cursor = get_connection_and_cursor()
    values_tpl = tuple(updated_val.model_dump().values())
    values_tpl += (val_id,)
    try:
        connection,cursor = get_connection_and_cursor()
        cursor.execute(sql_quary,values_tpl)
        connection.commit()
        return True
    finally:
        cursor.close()
        
def delete(val_id: int,table_name:str):
    sql_quary = f"delete from {table_name} where id=%s;"
    res = get_value_by_id(val_id,table_name)
    if not res:
        return -1
    connection,cursor = get_connection_and_cursor()
    try:
        cursor.execute(sql_quary,(val_id,))
        if table_name=='rooms':
            res = get_booking_from_room_id(val_id)
            if res:
                return True in [dicti['status'] == 'OPEN' for dicti in res]
        connection.commit()
        return True
    finally:
        cursor.close()
            
def get_booking_from_room_id(room_id:int):
    sql_quary = "select * from bookings where room_id = %s"
    connection,cursor = get_connection_and_cursor()
    try:
        cursor.execute(sql_quary,(room_id,))
        return cursor.fetchall()
    finally:
        cursor.close()
        
def patch(val_id:int,table_name:str,val_name:str):
    sql_select = f"select {val_name} from {table_name} where id= %s;"
    sql_quary = f"update table {table_name} set {val_name}=%s where id = %s;"
    connection,cursor = get_connection_and_cursor()
    try:
        cursor.execute(sql_select,(val_id,))
        res = cursor.fetchone()
        res = not res
        if table_name == 'bookings':
            res = 'CANCELLED'
        cursor.execute(sql_quary,(res,val_id))
        connection.commit()
    finally:
        cursor.close()
        
def check_time(booking:Booking):
    current_time = datetime.datetime.now()
    if current_time>booking.start_time:
        return -1
    sql_quary_start = "select start_time from bookings where room_id = %s;"
    sql_quary_duration = "select duration_minutes from rooms where id = %s;"
    connection , cursor = get_connection_and_cursor()
    try:
        cursor.execute(sql_quary_start,(booking.room_id,))
        start_times =cursor.fetchall()
        cursor.execute(sql_quary_duration,(booking.room_id,))
        duration = cursor.fetchone()
        for start in start_times:
            delta = datetime.timedelta(abs(booking.start_time-start))
            if delta.minutes<duration:
                return None
        return True
    finally:
        cursor.close()
                
        
        
        
    
        
        
    
    
        
        


        
        
    