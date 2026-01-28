from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base

# SQLALCHEMY_DATABASE_URL = "sqlite:///./todosapp.db"

# engine = create_engine(
#     SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
# )


# PG4_DATABASE_URL = "postgresql://postgres:qwerty%40123@localhost/TodoApplicationDatabase"

mysql_DATABASE_URL = "mysql+pymysql://root:qwerty%40123@127.0.0.1:3306/TodoApplicationDatabase"

engine = create_engine(
    # SQLALCHEMY_DATABASE_URL,
    # connect_args={'check_same_thread':False}
    
    # PG4_DATABASE_URL
    
    mysql_DATABASE_URL
)

SessinLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
