from flask import request
from pyodide.ffi import run_sync


class D1Cursor:
    def __init__(self, result):
        self.rows = list(result.results or [])
        self.lastrowid = result.meta.last_row_id
        self.rowcount = result.meta.changes
        self.position = 0

    def fetchone(self):
        if self.position >= len(self.rows):
            return None
        row = self.rows[self.position]
        self.position += 1
        return row

    def fetchall(self):
        rows = self.rows[self.position:]
        self.position = len(self.rows)
        return rows

    def __iter__(self):
        return iter(self.fetchall())


class D1Connection:
    def __init__(self):
        self.db = request.environ["workers.env"].DB

    def prepare(self, sql, parameters=()):
        values = [
            list(value) if isinstance(value, bytes) else value
            for value in parameters
        ]
        statement = self.db.prepare(sql)
        return statement.bind(*values) if values else statement

    def execute(self, sql, parameters=()):
        async def execute_query():
            result = await self.prepare(sql, parameters).all()
            return D1Cursor(result)

        return run_sync(execute_query())

    def batch(self, operations):
        async def execute_batch():
            statements = [
                self.prepare(sql, parameters)
                for sql, parameters in operations
            ]
            results = await self.db.batch(statements)
            return [D1Cursor(result) for result in results]

        return run_sync(execute_batch())

    def close(self):
        pass


def connect_d1():
    return D1Connection()
