import pymysql


class Database:
    def __init__(self,  port=3306, charset='utf8mb4'):
        self.host = 'localhost'
        self.user = 'mysql'
        self.password = '123435'
        self.database = 'student'
        self.port = port
        self.charset = charset
        self.connection = None
        self.cursor = None

    def connect(self):
        try:
            self.connection = pymysql.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database,
                port=self.port,
                charset=self.charset
            )
            self.cursor = self.connection.cursor(pymysql.cursors.DictCursor)
        except pymysql.Error as e:
            print(f"数据库连接失败: {e}")

    def close(self):
        if self.cursor:
            self.cursor.close()
        if self.connection:
            self.connection.close()

    def add_data(self, sql):
        """
        向指定表中添加数据
        :param table: 表名
        :param data: 要添加的数据，字典形式，键为列名，值为对应的值
        :return: 插入成功返回 True，失败返回 False
        """
        
        try:
            self.connect()
            self.cursor.execute(sql)
            self.connection.commit()
            return True
        except pymysql.Error as e:
            print(f"数据添加失败: {e}")
            self.connection.rollback()
            return False
        finally:
            self.close()

    def query_one(self, sql):
        """
        查询一条数据
        :param table: 表名
        :param condition: 查询条件，字典形式，键为列名，值为对应的值
        :param fields: 要查询的字段，默认为所有字段
        :return: 查询到的数据，字典形式
        """
       
        try:
            self.connect()
            self.cursor.execute(sql)
            return self.cursor.fetchone()
        except pymysql.Error as e:
            print(f"数据查询失败: {e}")
            return None
        finally:
            self.close()

    def query_many(self, sql):
        """
        查询多条数据
        :param table: 表名
        :param condition: 查询条件，字典形式，键为列名，值为对应的值
        :param fields: 要查询的字段，默认为所有字段
        :return: 查询到的数据列表，每个元素为字典形式
        """
       
        try:
            self.connect()
            self.cursor.execute(sql)
            return self.cursor.fetchall()
        except pymysql.Error as e:
            print(f"数据查询失败: {e}")
            return None
        finally:
            self.close()

    