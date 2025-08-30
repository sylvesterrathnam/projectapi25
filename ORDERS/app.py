from fastapi import FastAPI
# Function to get database connection and cursor
import pymysql
from fastapi import HTTPException

app = FastAPI()

db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'admin123',
    'database': 'projectapi'
}

def get_db_cursor():
    try:
        # Establish the connection
        connection = pymysql.connect(**db_config, cursorclass=pymysql.cursors.DictCursor)
        cursor = connection.cursor()
        print(f'The connection was made successfully to the db')
        return connection, cursor
    except Exception as e:
        # Handle any exception and raise HTTPException
        print(f'There was an error in the connection: {e}')
        raise HTTPException(status_code=500, detail="Database connection failed")
    
get_db_cursor()

# we import our api module so that the view functions can be registered at runtime

from ORDERS.API import api