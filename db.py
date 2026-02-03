import mysql.connector
import json

def get_connection():
    with open("config.json") as f:
        cfg = json.load(f)
    return mysql.connector.connect(
        host=cfg["host"],
        user=cfg["user"],
        password=cfg["password"],
        database=cfg["database"]
    )