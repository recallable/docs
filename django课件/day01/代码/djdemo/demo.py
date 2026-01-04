from typing import *
import pymysql
import redis
import pymongo
import psycopg2


class DB(object):
    def __init__(self, user: str, password: str, dbname: str = "", host: str = "127.0.0.1", port: int = 3306):
        self.user = user
        self.password = password
        self.dbname = dbname
        self.host = host
        self.port = port

    def connect(self):
        pass


class MySQL(DB):
    def connect(self):
        conn = pymysql.connect(host=self.host, user=self.user, database=self.dbname, password=self.password, port=self.port, charset='utf8mb4')
        self.client = conn.cursor(cursor=pymysql.cursors.DictCursor)
        return self.client


class PostgreSQL(DB):
    def connect(self):
        conn = psycopg2.connect(host=self.host, port=self.port, dbname=self.dbname, user=self.user, password=self.password)
        self.client = conn.cursor()
        return self.client


class Redis(DB):
    def connect(self):
        dbname = 0 if self.dbname is None else int(self.dbname)
        self.client = redis.Redis(host=self.host, port=self.port, db=dbname, username=self.user, password=self.password)
        return self.client


class MongoDB(DB):
    def connect(self):
        conn = pymongo.MongoClient(self.host, self.port, username=self.user, password=self.password, serverSelectionTimeoutMS=2000)
        if self.dbname:
            conn = conn[self.dbname]
        return conn


if __name__ == '__main__':
    db = MySQL("uric_user", "uri21c", None, "127.0.0.1", 3307)
    client = db.connect()
    client.execute("show databases")
    print(client.fetchall())

    db = PostgreSQL("root", "12345", None, "127.0.0.1", 5432)
    client = db.connect()

    # db = Redis(None, "ur2ic", None, "127.0.0.1", 6370)
    # client = db.connect()
    # client.keys("*")

    # db = MongoDB("root", "12456", None, "127.0.0.1", 27017)
    # client = db.connect()
    # print(client.list_databases())