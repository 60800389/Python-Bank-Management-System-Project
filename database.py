
# Database Management Banking

import mysql.connector as sql

mydb = sql.connect(
    host="localhost",
    user="root",
    password="123piyush",
    database="bank"
)


def db_query(query, params=None):

    cursor = mydb.cursor()

    try:
        cursor.execute(query, params or ())

        if cursor.with_rows:
            result = cursor.fetchall()
        else:
            result = cursor.rowcount
            mydb.commit()

        return result

    except Exception:
        mydb.rollback()
        raise

    finally:
        cursor.close()


def createcustomertable():

    query = """
        CREATE TABLE IF NOT EXISTS customers (
            username VARCHAR(20) NOT NULL UNIQUE,
            password VARCHAR(255) NOT NULL,
            name VARCHAR(50) NOT NULL,
            age INTEGER NOT NULL,
            city VARCHAR(50) NOT NULL,
            balance INTEGER NOT NULL DEFAULT 0,
            account_number BIGINT NOT NULL UNIQUE,
            status BOOLEAN NOT NULL DEFAULT TRUE
        )
    """

    db_query(query)
    print("Customer Table Created Successfully!")


if __name__ == "__main__":
    createcustomertable()