class SQLValidator:

    @staticmethod
    def validate(sql):

        sql = sql.lower()

        blocked = [
            "drop",
            "delete",
            "truncate",
            "alter",
            "update",
            "insert"
        ]

        for keyword in blocked:

            if keyword in sql:
                return False

        return True