write-host "==================================="
write-host "Starting virual enviroment..."
write-host "==================================="

py -m venv .venv
./venv/Scripts/Activate.ps1

write-host "OK✅"

write-host "==================================="
write-host "Installing libraries..."
write-host "==================================="

pip install -r requirements.txt

write-host "OK😊☑️"

write-host "==================================="
write-host "Check if docker is installed on computer..."
write-host "==================================="

winget install docker 
winget install Microsoft.Wsl

write-host "OK☑️"

write-host "==================================="
write-host "Starting Docker Desktop..."
write-host "==================================="

docker desktop start

write-host "OK😉☑️"

write-host "==================================="
write-host "Runing MYSQL in Docker container..."
write-host "==================================="

docker run -d --name escape_room -p 3306:3306 -v escape_room_mysql:/var/lib/mysql -e MYSQL_ALLOW_EMPTY_PASSWORD=yes -e MYSQL_DATABASE=escape_room_db. mysql:8.4
docker start escape_room

write-host "OK😁☑️"

sleep -seconds 5


write-host "==================================="
write-host "Runing uvicorn server..."
write-host "==================================="

write-host "OK😍☑️"

write-host "==================================="
write-host "now youre up on..."
write-host "http://127.0.0.1:8000/docs"
write-host "==================================="


uvicorn main:app --reload










