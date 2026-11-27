
import os
from dotenv import load_dotenv
load_dotenv()

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base , sessionmaker

# db_owner = 'ilyos'
# password = 1234
# db_name = 'fastapi'

db_owner = os.getenv('OWNER')
password = os.getenv('PASSWORD')
db_name = os.getenv('DB_NAME')


engine = create_engine(f"postgresql://{db_owner}:{password}@localhost/{db_name}",echo=True)



Base = declarative_base()

Sessionlocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False)