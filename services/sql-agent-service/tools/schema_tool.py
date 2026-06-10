from config import get_connection


class SchemaTool:

    @staticmethod
    def get_schema():

        conn = get_connection()

        cur = conn.cursor()

        cur.execute("""
        SELECT
            table_name,
            column_name
        FROM information_schema.columns
        WHERE table_schema='public'
        ORDER BY table_name;
        """)

        rows = cur.fetchall()

        cur.close()
        conn.close()

        schema = {}

        for table, column in rows:

            if table not in schema:
                schema[table] = []

            schema[table].append(column)

        return schema