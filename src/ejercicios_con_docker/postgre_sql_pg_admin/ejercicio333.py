import psycopg2

from ejercicios_con_docker.postgre_sql_pg_admin.shared_db import DB_CONFIG

conexion1 = psycopg2.connect(**DB_CONFIG)
cursor1=conexion1.cursor()
sql="insert into articulos(descripcion, precio) values (%s,%s)"
datos=("naranjas", 23.50)
cursor1.execute(sql, datos)
datos=("peras", 34)
cursor1.execute(sql, datos)
datos=("bananas", 25)
cursor1.execute(sql, datos)
conexion1.commit()
conexion1.close()
