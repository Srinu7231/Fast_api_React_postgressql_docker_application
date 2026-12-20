from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

# db_url = "postgresql://username:password@localhost:5432/"

## useing postgresql with docker

# docker run --name my-postgres \
#   -e POSTGRES_USER=myuser \
#   -e POSTGRES_PASSWORD=mypassword \
#   -e POSTGRES_DB=mydatabase \
#   -p 5432:5432 \
#   -d pgvector/pgvector:pg16

db_url = "postgresql://myuser:mypassword@localhost:5432/mydatabase"

engine = create_engine(db_url)

SessionLocal = sessionmaker(autocommit=False, autoflush = False, bind=engine)