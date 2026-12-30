import threading

_replica_lock = threading.RLock()

class CloudRow:
    def __init__(self, columns, values):
        self.columns = tuple(columns)
        self.values = tuple(values)

    def __getitem__(self, key):
        if isinstance(key, (int, slice)):
            return self.values[key]
        return self.values[self.columns.index(key)]

    def keys(self):
        return self.columns

    def __iter__(self):
        return iter(self.values)

    def __len__(self):
        return len(self.values)


class CloudCursor:
    def __init__(self, cursor):
        self.cursor = cursor

    def convert(self, row):
        if row is None:
            return None
        columns = [col[0] for col in self.cursor.description]
        return CloudRow(columns, row)

    def fetchone(self):
        return self.convert(self.cursor.fetchone())

    def fetchall(self):
        return [self.convert(row) for row in self.cursor.fetchall()]

    def __iter__(self):
        return iter(self.fetchall())

    @property
    def lastrowid(self):
        return self.cursor.lastrowid

    @property
    def description(self):
        return self.cursor.description

    def close(self):
        self.cursor.close()

class CloudConnection:
    def __init__(self, connection):
        self.connection = connection

    def execute(self, sql, parameters=()):
        return CloudCursor(
            self.connection.execute(sql, parameters)
        )

    def executemany(self, sql, parameters):
        return self.connection.executemany(sql, parameters)

    def commit(self):
        self.connection.commit()
        self.connection.sync()

    def rollback(self):
        self.connection.rollback()

    def close(self):
        if getattr(self, "_closed", False):
            return
        self._closed = True
        try:
            self.connection.close()
        finally:
            _replica_lock.release()

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        if exc_type is None:
            self.commit()
        else:
            self.rollback()
        return False


def connect_cloud(path):
    import os
    import libsql

    _replica_lock.acquire()
    connection = None

    try:
        connection = libsql.connect(
            path,
            sync_url=os.environ["TURSO_DATABASE_URL"],
            auth_token=os.environ["TURSO_AUTH_TOKEN"]
        )

        connection.sync()
        return CloudConnection(connection)

    except BaseException:
        try:
            if connection is not None:
                connection.close()
        finally:
            _replica_lock.release()
        raise
