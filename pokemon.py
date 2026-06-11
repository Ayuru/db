import sqlite3
from sqlite3 import Error

def create_connection(db_file):
    conn = None
    try:
        conn = sqlite3.connect(db_file)
        print(f"Connected to {db_file}, SQLite version: {sqlite3.sqlite_version}")
        return conn
    except Error as e:
        print(e)
        return None

def execute_sql(conn, sql):
   """ Execute sql
   :param conn: Connection object
   :param sql: a SQL script
   :return:
   """
   try:
       c = conn.cursor()
       c.execute(sql)
   except Error as e:
       print(e)


def add_pokemon(conn, pokemon):
   """
   Create a new project into the pokemon table
   :param conn:
   :param pokemon:
   :return: pokemon id
   """
   sql = '''INSERT INTO pokemon(name, type, max_hp)
             VALUES(?,?,?)'''
   cur = conn.cursor()
   cur.execute(sql, pokemon)
   conn.commit()
   return cur.lastrowid

def select_all(conn, table):
   """
   Query all rows in the table
   :param conn: the Connection object
   :return:
   """
   cur = conn.cursor()
   cur.execute(f"SELECT * FROM {table}")
   rows = cur.fetchall()

   return rows

def select_where(conn, table, **query):
   """
   Query tasks from table with data from **query dict
   :param conn: the Connection object
   :param table: table name
   :param query: dict of attributes and values
   :return:
   """
   cur = conn.cursor()
   qs = []
   values = ()
   for k, v in query.items():
       qs.append(f"{k}=?")
       values += (v,)
   q = " AND ".join(qs)
   cur.execute(f"SELECT * FROM {table} WHERE {q}", values)
   rows = cur.fetchall()
   return rows

def update(conn, table, id, **kwargs):
   """
   update status, begin_date, and end date of a task
   :param conn:
   :param table: table name
   :param id: row id
   :return:
   """
   parameters = [f"{k} = ?" for k in kwargs]
   parameters = ", ".join(parameters)
   values = tuple(v for v in kwargs.values())
   values += (id, )

   sql = f''' UPDATE {table}
             SET {parameters}
             WHERE id = ?'''
   try:
       cur = conn.cursor()
       cur.execute(sql, values)
       conn.commit()
       print("OK")
   except sqlite3.OperationalError as e:
       print(e)

def delete_where(conn, table, **kwargs):
   """
   Delete from table where attributes from
   :param conn:  Connection to the SQLite database
   :param table: table name
   :param kwargs: dict of attributes and values
   :return:
   """
   qs = []
   values = tuple()
   for k, v in kwargs.items():
       qs.append(f"{k}=?")
       values += (v,)
   q = " AND ".join(qs)

   sql = f'DELETE FROM {table} WHERE {q}'
   cur = conn.cursor()
   cur.execute(sql, values)
   conn.commit()
   print("Deleted")

def delete_all(conn, table):
   """
   Delete all rows from table
   :param conn: Connection to the SQLite database
   :param table: table name
   :return:
   """
   sql = f'DELETE FROM {table}'
   cur = conn.cursor()
   cur.execute(sql)
   conn.commit()
   print("Deleted")




if __name__ == '__main__':

    create_pokemon_sql = """
        CREATE TABLE IF NOT EXISTS pokemon (
            id integer PRIMARY KEY AUTOINCREMENT,
            name text NOT NULL,
            type text NOT NULL,
            max_hp integer NOT NULL
        );
    """

    pikachu = ("Pikachu", "electric", "275")
    raichu = ("Raichu", "electric", "373")

    db_file = r"C:\Users\ayuru\Desktop\Py\db\pokemon.db"
    conn = create_connection(db_file)

    if conn is not None:
        execute_sql(conn, create_pokemon_sql)
        add_pokemon(conn, pikachu)
        add_pokemon(conn, raichu)
        print(select_all(conn, "pokemon"))      
        update(conn, "pokemon", 1, max_hp=274)
        delete_where(conn, "pokemon", id=2)
        print(select_all(conn, "pokemon"))  
        delete_all(conn, "pokemon")
        conn.close()