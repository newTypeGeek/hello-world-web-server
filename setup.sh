export POSTGRES_USERNAME="user"
export POSTGRES_PASSWORD="password"
export POSTGRES_HOST="localhost"
export POSTGRES_PORT="5432"

cd src && alembic upgrade head
cd ..
python src/main.py