from mysql.connector.abstracts import MySQLCursorAbstract
from mysql.connector import connect

def create_tabels():
    connection= connect(
        host = '127.0.0.1',
        port = '3306',
        user = 'root',
        database = 'escape_room_db',
        autocommit = True
    )
    cursor= connection.cursor()
    try:
        create_rooms(cursor)
        create_teams(cursor)
        create_puzzles(cursor)
        create_bookings(cursor)
        create_games(cursor)
        create_game_puzzles(cursor)
    except Exception as e:
        print(e)
    finally:
        cursor.close()
        connection.close()
    
def create_rooms(cursor:MySQLCursorAbstract):
    sql_quary = """
    create table if not exists rooms(
        id int primary key auto_increment,
        name varchar(255) not null,
        difficulty enum('EASY','MEDIUM','HARD') not null,
        duration_minutes int not null,
        max_players int not null,
        is_active bool not null default true);"""
    try:
        cursor.execute(sql_quary)
    except Exception as e:
        raise Exception(f"Error creating table rooms:{e}")
    else:
        print("Table rooms created")
        
def create_teams(cursor:MySQLCursorAbstract):
    sql_quary = """
    create table if not exists teams(
        id int primary key auto_increment,
        name varchar(255) not null,
        player_count int not null);"""
    try:
        cursor.execute(sql_quary)
    except Exception as e:
        raise Exception(f"Error creating table teams:{e}")  
    else:
        print("Table teams created")
        
def create_puzzles(cursor:MySQLCursorAbstract):
    sql_quary = """
    create table if not exists puzzles(
        id int primary key auto_increment,
        room_id int,
        question varchar(255) not null,
        puzzle_type enum('TEXT','NUMBER') not null,
        hint varchar(255) not null,
        FOREIGN KEY (room_id) REFERENCES rooms(id)
        );"""
    try:
        
        cursor.execute(sql_quary)
    except Exception as e:
        raise Exception(f"Error creating table puzzles:{e}")
    else:
        print("Table puzzles created")

def create_bookings(cursor:MySQLCursorAbstract):
    sql_quary = """
    create table if not exists bookings(
        id int primary key auto_increment,
        room_id int,
        team_id int,
        start_time timestamp not null,
        status enum('OPEN','IN_PROGRESS','CANCELLED','COMPLETED') default 'OPEN',
        foreign key (team_id) references teams(id),
        foreign key (room_id) references rooms(id)
        );"""
    try:
        cursor.execute(sql_quary)
    except Exception as e:
        raise Exception(f"Error creating table bookings")
    else:
        print("Table bookings created")

def create_games(cursor:MySQLCursorAbstract):
    sql_quary = """
    create table if not exists games(
        id int primary key auto_increment,
        status enum('IN_PROGRESS','CANCELLED','FINISHED') default 'IN_PROGRESS',
        time_used timestamp not null,
        hints_used int not null,
        mistakes int not null,
        solved_count int not null,
        score int not null);"""
    try:
        cursor.execute(sql_quary)
    except Exception as e:
        raise Exception(f"Error creating table games:{e}")
    else:
        print("Table games created")
        
def create_game_puzzles(cursor:MySQLCursorAbstract):
    sql_quary = """
    create table if not exists game_puzzles(
        id int primary key auto_increment,
        game_id int,
        puzzle_id int,
        is_solved bool not null,
        hint_used int not null,
        foreign key (puzzle_id) references puzzles(id),
        foreign key (game_id) references games(id)
        );"""
    try:
        cursor.execute(sql_quary)
    except Exception as e:
        raise Exception(f"Error creating table game_puzzles:{e}")
    else:
        print("Table game_puzzles created")