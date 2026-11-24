import pymysql.cursors

from log.request_log import Logger
from read_host.read_config import ENV_FILE, read_host_config


log = Logger()
MYSQL_CONFIG_NAMES = ("MYSQL_HOST", "MYSQLUSER", "MYSQLPASSWARD")


class DB:
    def __init__(self, table=None, *, env_file=ENV_FILE, host_file=None):
        config = read_host_config(host_file, env_file=env_file, names=MYSQL_CONFIG_NAMES)
        self.host = config["MYSQL_HOST"]
        self.user = config["MYSQLUSER"]
        self.password = config["MYSQLPASSWARD"]
        self.database = "bomb_pre"
        self.cursorclass = pymysql.cursors.DictCursor
        self.db = None
        self.cursor = None
        self._in_transaction = False

    def Connect(self):
        try:
            self.db = pymysql.connect(
                host=self.host,
                user=self.user,
                password=self.password,
                database=self.database,
                cursorclass=self.cursorclass,
            )
            self.cursor = self.db.cursor()
        except Exception:
            log.error("数据库连接失败")
            raise

    def begin_transaction(self):
        if self.db is None:
            self.Connect()
        self.db.autocommit(False)
        self._in_transaction = True

    def rollback(self):
        if self.db and self._in_transaction:
            self.db.rollback()
            self._in_transaction = False

    def GetData(self, sql):
        try:
            if self.db is None:
                self.Connect()
            self.cursor.execute(sql)
            return self.cursor.fetchall()
        except Exception:
            log.error("获取数据失败")
            raise

    def __edit(self, sql):
        try:
            if self.db is None:
                self.Connect()
            self.cursor.execute(sql)
            if not self._in_transaction and getattr(self, "allow_autocommit", True):
                self.db.commit()
            return True
        except Exception:
            log.error("数据库操作失败")
            if self._in_transaction:
                self.db.rollback()
            return False

    def Insert(self, sql):
        return self.__edit(sql)

    def Delete(self, sql):
        return self.__edit(sql)

    def Update(self, sql):
        return self.__edit(sql)

    def Commit(self):
        if self.db and self._in_transaction:
            self.db.commit()
            self._in_transaction = False

    def Create_cursor(self):
        if self.db is None:
            self.Connect()
        self.cursor = self.db.cursor()
        return self.cursor

    def Close(self):
        if self.cursor:
            self.cursor.close()
        if self.db:
            self.db.close()
        self.db = None
        self.cursor = None
