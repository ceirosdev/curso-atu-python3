EJERCICIOS BASE DE DATOS

EJERCICIOS DE CLASE JUEVES DIA 16 ABRIL

CREACIÓN DE TABLAS 3 TABLAS

1. 🎬 Cine

Diseñar una base de datos para gestionar la venta de entradas de un cine.

Tablas:

Películas (id_pelicula, título, género, duración)

Clientes (id_cliente, nombre, email)

Entradas (id_entrada, id_cliente, id_pelicula, fecha, asiento)

2. 🏋️ Gimnasio

Diseñar una base de datos para la gestión de un gimnasio.

Tablas:

Clientes (id_cliente, nombre, edad)

Actividades (id_actividad, nombre, horario)

Inscripciones (id_inscripcion, id_cliente, id_actividad, fecha)

3. 🍔 Pedidos de comida rápida

Diseñar una base de datos para un sistema básico de pedidos.

Tablas:

Clientes (id_cliente, nombre, teléfono)

Productos (id_producto, nombre, precio)

Pedidos (id_pedido, id_cliente, fecha, total)

CREACIÓN DE TABLAS 5 TABLAS

4. 🏨 Gestión hotelera

Diseñar una base de datos para gestionar las reservas de un hotel.

Tablas:

Clientes (id_cliente, nombre, teléfono, email)

Habitaciones (id_habitacion, número, tipo, precio_noche)

Reservas (id_reserva, id_cliente, id_habitacion, fecha_entrada, fecha_salida)

Servicios (id_servicio, nombre, precio)

Consumos (id_consumo, id_reserva, id_servicio, cantida

5. 🛒 Tienda online

Diseñar una base de datos para un ecommerce básico.

Tablas:

Clientes (id_cliente, nombre, email)

Productos (id_producto, nombre, precio)

Categorías (id_categoria, nombre)

Pedidos (id_pedido, id_cliente, fecha)

Detalle_Pedido (id_detalle, id_pedido, id_producto, cantidad)

INSERT INTO

          

1) CINE

Peliculas

INSERT INTO Peliculas (titulo, genero, duracion) VALUES

('Origen', 'Ciencia ficción', 148),

('Titanic', 'Drama', 195),

('Gladiator', 'Acción', 155),

('Toy Story', 'Animación', 81),

('Avatar', 'Fantasía', 162);

Clientes

INSERT INTO Clientes (nombre, email) VALUES

('Ana López', 'ana@gmail.com'),

('Luis García', 'luis@gmail.com'),

('María Pérez', 'maria@gmail.com'),

('Carlos Ruiz', 'carlos@gmail.com'),

('Elena Torres', 'elena@gmail.com');

Entradas

Aquí no pongo id_entrada si también es AUTO_INCREMENT, pero sí hay que poner las claves ajenas porque esas no se generan solas:

INSERT INTO Entradas (id_cliente, id_pelicula, fecha, asiento) VALUES

(1, 3, '2026-04-10', 'A1'),

(2, 1, '2026-04-10', 'A2'),

(3, 2, '2026-04-11', 'B4'),

(4, 5, '2026-04-11', 'C3'),

(5, 4, '2026-04-12', 'D5');

2) GIMNASIO

Clientes

INSERT INTO Clientes (nombre, edad) VALUES

('Alberto Sánchez', 34),

('Lucía Romero', 28),

('Pablo Díaz', 41),

('Sara Molina', 23),

('Javier Martín', 37);

Actividades

INSERT INTO Actividades (nombre, horario) VALUES

('Spinning', 'Lunes 18:00'),

('Yoga', 'Martes 17:00'),

('Pilates', 'Miércoles 19:00'),

('Crossfit', 'Jueves 20:00'),

('Zumba', 'Viernes 18:30');

Inscripciones

INSERT INTO Inscripciones (id_cliente, id_actividad, fecha) VALUES

(1, 1, '2026-04-01'),

(2, 2, '2026-04-02'),

(3, 4, '2026-04-02'),

(4, 5, '2026-04-03'),

(5, 3, '2026-04-03');

3) PEDIDOS DE COMIDA RÁPIDA

Clientes

INSERT INTO Clientes (nombre, telefono) VALUES

('Marta Gil', '600111111'),

('Raúl Vega', '600222222'),

('Laura Cano', '600333333'),

('Sergio León', '600444444'),

('Nuria Soto', '600555555');

Productos

INSERT INTO Productos (nombre, precio) VALUES

('Hamburguesa', 6.50),

('Patatas', 2.50),

('Refresco', 1.80),

('Pizza', 8.90),

('Ensalada', 5.20);

Pedidos

INSERT INTO Pedidos (id_cliente, fecha, total) VALUES

(1, '2026-04-10', 8.30),

(2, '2026-04-10', 11.40),

(3, '2026-04-11', 5.20),

(4, '2026-04-11', 8.90),

(5, '2026-04-12', 10.80);

4) GESTIÓN HOTELERA

Clientes

INSERT INTO Clientes (nombre, telefono, email) VALUES

('Juan Pérez', '611111111', 'juan@gmail.com'),

('Carmen Ruiz', '622222222', 'carmen@gmail.com'),

('Miguel Torres', '633333333', 'miguel@gmail.com'),

('Paula Díaz', '644444444', 'paula@gmail.com'),

('Rosa León', '655555555', 'rosa@gmail.com');

Habitaciones

INSERT INTO Habitaciones (numero, tipo, precio_noche) VALUES

(101, 'Individual', 55.00),

(102, 'Doble', 80.00),

(201, 'Suite', 140.00),

(202, 'Doble', 85.00),

(301, 'Familiar', 120.00);

Reservas

INSERT INTO Reservas (id_cliente, id_habitacion, fecha_entrada, fecha_salida) VALUES

(1, 2, '2026-04-20', '2026-04-23'),

(2, 1, '2026-04-21', '2026-04-22'),

(3, 3, '2026-04-22', '2026-04-25'),

(4, 5, '2026-04-23', '2026-04-27'),

(5, 4, '2026-04-24', '2026-04-26');

Servicios

INSERT INTO Servicios (nombre, precio) VALUES

('Minibar', 3.00),

('Spa', 20.00),

('Parking', 10.00),

('Lavandería', 6.00),

('Desayuno', 12.00);

Consumos

INSERT INTO Consumos (id_reserva, id_servicio, cantidad) VALUES

(1, 1, 4),

(1, 5, 2),

(2, 3, 1),

(3, 2, 2),

(4, 4, 3);

5) TIENDA ONLINE

Clientes

INSERT INTO Clientes (nombre, email) VALUES

('Andrea Muñoz', 'andrea@gmail.com'),

('David Ramos', 'david@gmail.com'),

('Cristina Vega', 'cristina@gmail.com'),

('Mario Castro', 'mario@gmail.com'),

('Silvia Peña', 'silvia@gmail.com');

Productos

INSERT INTO Productos (nombre, precio) VALUES

('Portátil', 750.00),

('Ratón', 18.50),

('Teclado', 35.90),

('Monitor', 149.99),

('Auriculares', 42.00);

Categorias

INSERT INTO Categorias (nombre) VALUES

('Informática'),

('Periféricos'),

('Imagen'),

('Audio'),

('Oficina');

Pedidos

INSERT INTO Pedidos (id_cliente, fecha) VALUES

(1, '2026-04-05'),

(2, '2026-04-06'),

(3, '2026-04-07'),

(4, '2026-04-08'),

(5, '2026-04-09');

Detalle_Pedido

INSERT INTO Detalle_Pedido (id_pedido, id_producto, cantidad) VALUES

(1, 1, 1),

(1, 2, 1),

(2, 4, 2),

(3, 5, 1),

(4, 3, 1),

(5, 2, 2);

**********************************************************

AÑADIR A LAS TABLAS QUE HICIMOS EL MARTES ESTOS DATOS

1) TiendaPc-------------------------------------------------------------------

clientes********************

Juan Pérez

María López

Carlos Ruiz

Ana Torres

Lucía Gómez

productos*****************

Portátil Lenovo			799.99

Ratón inalámbrico		19.95

Teclado mecánico		45.50

Monitor 24 pulgadas	149.00

Disco SSD 1TB				89.90

ventas

1	1	2026-04-01

2	2	2026-04-02

3	4	2026-04-03

1	5	2026-04-05

4	3	2026-04-06

2) Biblioteca-----------------------------------------------------

autores**************************

Gabriel García Márquez	Colombia

Isabel Allende	Chile

Miguel de Cervantes	España

Julio Verne	Francia

Jane Austen	Reino Unido

libros**************************

Cien años de soledad					1967	1

La casa de los espíritus			1982	2

Don Quijote de la Mancha			1605	3

Viaje al centro de la Tierra	1864	4

Orgullo y prejuicio						1813	5

prestamos**************************

1	Alberto Sánchez	2026-04-01

3	Laura Jiménez		2026-04-02

2	Sergio Molina		2026-04-04

5	Elena Castro		2026-04-06

4	Pablo Rojas			2026-04-07

5) fincasImperator--------------------------------------

comunidad**************************

Calle Granada 12	Antonio Pérez

Avenida Andalucía 45	Carmen Ruiz

Plaza Mayor 8	José Martín

Calle Sevilla 21	Laura Gómez

Camino del Sol 3	Pedro López

propietarios**************************

1	Manuel Torres				1A

1	Rosa Jiménez				2B

2	David Sánchez				3C

3	Marta León				Bajo A

4	Sonia Pérez					4D

pagos**************************

1	65.00	Sí

2	65.00	No

3	72.50	Sí

4	58.00	Sí

5	80.00	No

6) petimperator---------------------------------------------------

dueno**************************

Ana Martín	600123123

Luis Romero	611234234

Marta Pérez	622345345

Carlos Díaz	633456456

Sonia Vega	644567567

mascota**************************

Toby	Perro	Labrador					1

Luna	Gato	Siamés						2

Rocky	Perro	Pastor Alemán			3

Nala	Gato	Persa							4

Coco	Conejo	Belier					5

pagos**************************

Baño y corte						25.00	Sí	1

Vacunación							40.00	No	2

Consulta veterinaria		35.00	Sí	3

Limpieza dental					50.00	No	4

Desparasitación					18.00	Sí	5

7) asesoriaImperator---------------------------------

clientes**************************

Juan Gómez	600111222	juan@gmail.com

Laura Pérez	611222333	laura@gmail.com

Miguel Ruiz	622333444	miguel@gmail.com

Carmen León	633444555	carmen@gmail.com

Raúl Torres	644555666	raul@gmail.com

servicios**************************

Declaración de la renta	60.00

Alta de autónomo	95.00

Gestión de nóminas	120.00

Asesoría contable mensual	150.00

Constitución de empresa	300.00

facturas**************************

1	1	Sí

2	2	No

3	4	Sí

4	3	Sí

5	5	No

Consultas

**1) BASE DE DATOS** **TiendaPc**

**Consultas resueltas**

**Consulta sencilla**

Mostrar el nombre de todos los clientes.

SELECT nombre FROM clientes;

**Consulta con JOIN**

Mostrar el nombre del cliente, el nombre del producto y la fecha de cada venta.

SELECT clientes.nombre, productos.nombre, ventas.fecha FROM ventas JOIN clientes ON ventas.id_cliente = clientes.id_cliente JOIN productos ON ventas.id_producto = productos.id_producto;

**Consulta agrupada**

Mostrar cuántas ventas ha realizado cada cliente.

SELECT id_cliente, COUNT(*) AS total_ventas FROM ventas GROUP BY id_cliente;

**Consulta con campo calculado**

Mostrar el nombre del producto, su precio y el precio con IVA del 21%.

SELECT nombre, precio, precio * 1.21 AS precio_con_iva FROM productos;

**Enunciados para el alumnado**

- Mostrar todos los productos con un precio mayor de 50 euros. 

- Mostrar los nombres de los clientes ordenados alfabéticamente. 

- Mostrar las ventas realizadas después del 2 de abril de 2026. 

- Mostrar el nombre del cliente y la fecha de sus ventas. 

- Mostrar el nombre del producto vendido en cada venta. 

- Mostrar cuántas veces se ha vendido cada producto. 

- Mostrar el precio medio de los productos. 

- Mostrar el producto más caro. 

- Mostrar el nombre del producto y el precio con un descuento del 10%. 

- Mostrar el nombre del producto y cuánto costaría si se le suman 5 euros. 

**2) BASE DE DATOS Biblioteca**

**Consultas resueltas**

**Consulta sencilla**

Mostrar el título y el año de publicación de todos los libros.

SELECT titulo, anio_publicacion FROM libros;

**Consulta con JOIN**

Mostrar el título del libro y el nombre de su autor.

SELECT libros.titulo, autores.nombre FROM libros JOIN autores ON libros.id_autor = autores.id_autor;

**Consulta agrupada**

Mostrar cuántos libros tiene cada autor.

SELECT id_autor, COUNT(*) AS total_libros FROM libros GROUP BY id_autor;

**Consulta con campo calculado**

Mostrar el título del libro y los años transcurridos desde su publicación hasta 2026.

SELECT titulo, anio_publicacion, 2026 - anio_publicacion AS antiguedad FROM libros;

**Enunciados para el alumnado**

- Mostrar todos los autores de España. 

- Mostrar los libros publicados antes del año 1900. 

- Mostrar los nombres de los lectores de la tabla préstamos. 

- Mostrar el título del libro y el nombre del lector que lo tiene prestado. 

- Mostrar el título del libro, el autor y el país del autor. 

- Mostrar cuántos préstamos hay registrados. 

- Mostrar cuántos libros tiene cada autor. 

- Mostrar el año medio de publicación de los libros. 

- Mostrar el título del libro y cuántos años tenía en 2020. 

- Mostrar el título del libro y un campo calculado llamado “siglo” aproximado dividiendo el año entre 100. 

**3) BASE DE DATOS** **fincasImperator**

**Consultas resueltas**

**Consulta sencilla**

Mostrar el nombre de todos los propietarios.

SELECT nombre FROM propietarios;

**Consulta con JOIN**

Mostrar el nombre del propietario, su piso y la dirección de su comunidad.

SELECT propietarios.nombre, propietarios.piso, comunidad.direccion FROM propietarios JOIN comunidad ON propietarios.id_comunidad = comunidad.id_comunidad;

**Consulta agrupada**

Mostrar cuántos propietarios hay en cada comunidad.

SELECT id_comunidad, COUNT(*) AS total_propietarios FROM propietarios GROUP BY id_comunidad;

**Consulta con campo calculado**

Mostrar el recibo, y el recibo con un recargo de 5 euros.

SELECT recibo, recibo + 5 AS recibo_con_recargo FROM pagos;

**Enunciados para el alumnado**

- Mostrar todas las comunidades con su dirección y presidente. 

- Mostrar los propietarios del piso 1A o 2B. 

- Mostrar los pagos que están marcados como “No”. 

- Mostrar el nombre del propietario y el importe de su recibo. 

- Mostrar el nombre del propietario, su piso y si ha pagado o no. 

- Mostrar cuántos propietarios hay por comunidad. 

- Mostrar la suma total de los recibos. 

- Mostrar el recibo medio pagado por los propietarios. 

- Mostrar el recibo y el importe con un descuento de 10 euros. 

- Mostrar el recibo y el importe anual suponiendo que se paga 12 veces al año. 

**4) BASE DE DATOS** **petimperator**

**Consultas resueltas**

**Consulta sencilla**

Mostrar el nombre y el animal de todas las mascotas.

SELECT nombre, animal FROM mascota;

**Consulta con JOIN**

Mostrar el nombre de la mascota y el nombre de su dueño.

SELECT mascota.nombre, dueno.nombre FROM mascota JOIN dueno ON mascota.id_dueno = dueno.id_dueno;

**Consulta agrupada**

Mostrar cuántas mascotas tiene cada dueño.

SELECT id_dueno, COUNT(*) AS total_mascotas FROM mascota GROUP BY id_dueno;

**Consulta con campo calculado**

Mostrar la descripción del trabajo, el precio y el precio con IVA del 21%.

SELECT descripcion_trabajo, precio, precio * 1.21 AS precio_con_iva FROM pagos;

**Enunciados para el alumnado**

- Mostrar todas las mascotas que sean perros. 

- Mostrar las mascotas cuya raza sea Persa. 

- Mostrar los dueños ordenados por nombre. 

- Mostrar el nombre de la mascota y el teléfono de su dueño. 

- Mostrar el nombre del dueño y el trabajo realizado. 

- Mostrar cuántos pagos hay marcados como “Sí”. 

- Mostrar el precio medio de los trabajos realizados. 

- Mostrar cuántas mascotas hay de cada tipo de animal. 

- Mostrar el precio y el precio con un descuento del 15%. 

- Mostrar el precio y cuánto costaría si se repite el trabajo dos veces. 

**5) BASE DE DATOS** **asesoriaImperator**

**Consultas resueltas**

**Consulta sencilla**

Mostrar el nombre y el email de todos los clientes.

SELECT nombre, email FROM clientes;

**Consulta con JOIN**

Mostrar el nombre del cliente y la descripción del servicio contratado.

SELECT clientes.nombre, servicios.descripcion FROM facturas JOIN clientes ON facturas.id_cliente = clientes.id_cliente JOIN servicios ON facturas.id_servicio = servicios.id_servicio;

**Consulta agrupada**

Mostrar cuántas facturas tiene cada cliente.

SELECT id_cliente, COUNT(*) AS total_facturas FROM facturas GROUP BY id_cliente;

**Consulta con campo calculado**

Mostrar la descripción del servicio, su precio y el precio con IVA del 21%.

SELECT descripcion, precio, precio * 1.21 AS precio_con_iva FROM servicios;

**Enunciados para el alumnado**

- Mostrar todos los clientes ordenados por nombre. 

- Mostrar los servicios con precio superior a 100 euros. 

- Mostrar las facturas no pagadas. 

- Mostrar el nombre del cliente y si su factura está pagada. 

- Mostrar el nombre del cliente, el servicio y su precio. 

- Mostrar cuántos servicios distintos aparecen en las facturas. 

- Mostrar cuántas facturas hay pagadas y cuántas no. 

- Mostrar el precio medio de los servicios. 

- Mostrar la descripción del servicio y su precio con un descuento del 20%. 

- Mostrar la descripción del servicio y el precio anual si se contratara 12 veces. 

1) BASE DE DATOS Cine

**Consultas resueltas**

**Consulta sencilla**

Mostrar el título y el género de todas las películas.

SELECT titulo, genero FROM peliculas;

**Consulta con JOIN**

Mostrar el nombre del cliente, el título de la película y la fecha de la entrada.

SELECT clientes.nombre, peliculas.titulo, entradas.fecha FROM entradas JOIN clientes ON entradas.id_cliente = clientes.id_cliente JOIN peliculas ON entradas.id_pelicula = peliculas.id_pelicula;

**Consulta agrupada**

Mostrar cuántas entradas se han vendido por película.

SELECT id_pelicula, COUNT(*) AS total_entradas FROM entradas GROUP BY id_pelicula;

**Consulta con campo calculado**

Mostrar el título de la película y su duración en horas aproximadas.

SELECT titulo, duracion, duracion / 60 AS duracion_horas FROM peliculas;

**Enunciados para el alumnado**

- Mostrar todas las películas del género Drama. 

- Mostrar las películas cuya duración sea mayor de 120 minutos. 

- Mostrar los nombres de los clientes ordenados alfabéticamente. 

- Mostrar el nombre del cliente y el asiento de su entrada. 

- Mostrar el título de la película y el asiento reservado. 

- Mostrar cuántas entradas ha comprado cada cliente. 

- Mostrar cuántas películas hay de cada género. 

- Mostrar la duración media de las películas. 

- Mostrar el título de la película y cuánto duraría si se añaden 10 minutos extra. 

- Mostrar el título de la película y la mitad de su duración. 

2) BASE DE DATOS Gimnasio

**Consultas resueltas**

**Consulta sencilla**

Mostrar el nombre y la edad de todos los clientes.

SELECT nombre, edad FROM clientes;

**Consulta con JOIN**

Mostrar el nombre del cliente, el nombre de la actividad y la fecha de inscripción.

SELECT clientes.nombre, actividades.nombre, inscripciones.fecha FROM inscripciones JOIN clientes ON inscripciones.id_cliente = clientes.id_cliente JOIN actividades ON inscripciones.id_actividad = actividades.id_actividad;

**Consulta agrupada**

Mostrar cuántos clientes hay inscritos en cada actividad.

SELECT id_actividad, COUNT(*) AS total_inscritos FROM inscripciones GROUP BY id_actividad;

**Consulta con campo calculado**

Mostrar el nombre del cliente y su edad dentro de 5 años.

SELECT nombre, edad, edad + 5 AS edad_en_5_anios FROM clientes;

**Enunciados para el alumnado**

- Mostrar los clientes mayores de 30 años. 

- Mostrar las actividades cuyo horario contenga la palabra “Lunes”. 

- Mostrar los nombres de los clientes ordenados por edad. 

- Mostrar el nombre del cliente y la actividad en la que está inscrito. 

- Mostrar el nombre de la actividad y la fecha de inscripción. 

- Mostrar cuántas inscripciones tiene cada cliente. 

- Mostrar cuántas actividades hay registradas. 

- Mostrar la edad media de los clientes. 

- Mostrar el nombre del cliente y el doble de su edad. 

- Mostrar el nombre del cliente y los años que le faltan para cumplir 40. 

3) BASE DE DATOS PedidosComidaRapida

**Consultas resueltas**

**Consulta sencilla**

Mostrar el nombre y el precio de todos los productos.

SELECT nombre, precio FROM productos;

**Consulta con JOIN**

Mostrar el nombre del cliente, la fecha del pedido y el total.

SELECT clientes.nombre, pedidos.fecha, pedidos.total FROM pedidos JOIN clientes ON pedidos.id_cliente = clientes.id_cliente;

**Consulta agrupada**

Mostrar cuántos pedidos ha realizado cada cliente.

SELECT id_cliente, COUNT(*) AS total_pedidos FROM pedidos GROUP BY id_cliente;

**Consulta con campo calculado**

Mostrar el nombre del producto, su precio y el precio con IVA del 21%.

SELECT nombre, precio, precio * 1.21 AS precio_con_iva FROM productos;

**Enunciados para el alumnado**

- Mostrar los productos con precio inferior a 6 euros. 

- Mostrar los nombres de los clientes ordenados por nombre. 

- Mostrar los pedidos realizados después del día 10 de abril de 2026. 

- Mostrar el nombre del cliente y el total de su pedido. 

- Mostrar el nombre del cliente y su teléfono junto a la fecha del pedido. 

- Mostrar cuántos pedidos hay registrados. 

- Mostrar el total gastado por cada cliente. 

- Mostrar el precio medio de los productos. 

- Mostrar el nombre del producto y el precio con un descuento del 15%. 

- Mostrar el nombre del producto y el precio multiplicado por 2. 

4) BASE DE DATOS GestionHotelera

**Consultas resueltas**

**Consulta sencilla**

Mostrar el número, el tipo y el precio por noche de todas las habitaciones.

SELECT numero, tipo, precio_noche FROM habitaciones;

**Consulta con JOIN**

Mostrar el nombre del cliente, el número de habitación y la fecha de entrada.

SELECT clientes.nombre, habitaciones.numero, reservas.fecha_entrada FROM reservas JOIN clientes ON reservas.id_cliente = clientes.id_cliente JOIN habitaciones ON reservas.id_habitacion = habitaciones.id_habitacion;

**Consulta agrupada**

Mostrar cuántas reservas tiene cada cliente.

SELECT id_cliente, COUNT(*) AS total_reservas FROM reservas GROUP BY id_cliente;

**Consulta con campo calculado**

Mostrar el tipo de habitación, su precio por noche y el precio para 3 noches.

SELECT tipo, precio_noche, precio_noche * 3 AS precio_tres_noches FROM habitaciones;

**Enunciados para el alumnado**

- Mostrar las habitaciones de tipo Doble. 

- Mostrar las habitaciones con precio superior a 100 euros. 

- Mostrar los nombres de los clientes ordenados alfabéticamente. 

- Mostrar el nombre del cliente y la fecha de salida de su reserva. 

- Mostrar el nombre del cliente y el tipo de habitación reservada. 

- Mostrar cuántas reservas hay en total. 

- Mostrar cuántas habitaciones hay de cada tipo. 

- Mostrar el precio medio por noche de las habitaciones. 

- Mostrar el precio por noche y el precio para una semana. 

- Mostrar el nombre del servicio y su precio con IVA del 21%. 

5) BASE DE DATOS TiendaOnline

**Consultas resueltas**

**Consulta sencilla**

Mostrar el nombre y el precio de todos los productos.

SELECT nombre, precio FROM productos;

**Consulta con JOIN**

Mostrar el id del pedido, el nombre del producto y la cantidad pedida.

SELECT detalle_pedido.id_pedido, productos.nombre, detalle_pedido.cantidad FROM detalle_pedido JOIN productos ON detalle_pedido.id_producto = productos.id_producto;

**Consulta agrupada**

Mostrar cuántos pedidos ha realizado cada cliente.

SELECT id_cliente, COUNT(*) AS total_pedidos FROM pedidos GROUP BY id_cliente;

**Consulta con campo calculado**

Mostrar el nombre del producto, su precio y el precio con descuento de 10 euros.

SELECT nombre, precio, precio - 10 AS precio_descuento FROM productos;

**Enunciados para el alumnado**

- Mostrar los productos con precio mayor de 100 euros. 

- Mostrar los clientes ordenados por nombre. 

- Mostrar los pedidos realizados después del 6 de abril de 2026. 

- Mostrar el nombre del cliente y la fecha del pedido. 

- Mostrar el nombre del producto y la cantidad pedida. 

- Mostrar cuántas veces aparece cada producto en detalle_pedido. 

- Mostrar cuántos productos hay en total. 

- Mostrar el precio medio de los productos. 

- Mostrar el nombre del producto y su precio con IVA del 21%. 

- Mostrar el nombre del producto y el precio para comprar 3 unidades. 

EJERCICIOS CON DELETE, UPDATE, ALTER TABLE

Perfecto Alberto 👨‍🏫 — te preparo justo lo que necesitas: 👉 **consultas MUY sencillas** de DELETE, UPDATE y ALTER TABLE basadas en tus bases de datos del documento 

🧪 1. BASE DE DATOS: TiendaPc

**🔹** **UPDATE**

UPDATE clientes SET nombre = 'Juan Pérez Modificado' WHERE id_cliente = 1;

**🔹** **DELETE**

DELETE FROM ventas WHERE id_ventas = 1;

**🔹** **ALTER TABLE**

ALTER TABLE clientes ADD telefono VARCHAR(15);

📚 2. BASE DE DATOS: Biblioteca

**🔹** **UPDATE**

UPDATE libros SET anio_publicacion = 2000 WHERE id_libro = 1;

**🔹** **DELETE**

DELETE FROM prestamos WHERE id_prestamo = 2;

**🔹** **ALTER TABLE**

ALTER TABLE autores ADD edad INT;

🏢 3. BASE DE DATOS: fincasImperator

**🔹** **UPDATE**

UPDATE pagos SET pagado = 'Sí' WHERE id_pago = 2;

**🔹** **DELETE**

DELETE FROM propietarios WHERE id_comunidad = 1;

**🔹** **ALTER TABLE**

ALTER TABLE comunidad ADD ciudad VARCHAR(50);

🐶 4. BASE DE DATOS: petimperator

**🔹** **UPDATE**

UPDATE mascota SET animal = 'Perro' WHERE id_mascota = 2;

**🔹** **DELETE**

DELETE FROM pagos WHERE id_pago = 4;

**🔹** **ALTER TABLE**

ALTER TABLE dueno ADD direccion VARCHAR(100);

🧾 5. BASE DE DATOS: asesoriaImperator

**🔹** **UPDATE**

UPDATE facturas SET pagado = 'Sí' WHERE id_factura = 2;

**🔹** **DELETE**

DELETE FROM servicios WHERE id_servicio = 3;

**🔹** **ALTER TABLE**

ALTER TABLE clientes ADD empresa VARCHAR(50);

🎬 6. BASE DE DATOS: Cine

**🔹** **UPDATE**

UPDATE peliculas SET genero = 'Acción' WHERE id_pelicula = 1;

**🔹** **DELETE**

DELETE FROM entradas WHERE id_entrada = 3;

**🔹** **ALTER TABLE**

ALTER TABLE clientes ADD telefono VARCHAR(15);

🏋️ 7. BASE DE DATOS: Gimnasio

**🔹** **UPDATE**

UPDATE clientes SET edad = 30 WHERE id_cliente = 1;

**🔹** **DELETE**

DELETE FROM inscripciones WHERE id_inscripcion = 2;

**🔹** **ALTER TABLE**

ALTER TABLE actividades ADD monitor VARCHAR(50);

🍔 8. BASE DE DATOS: PedidosComidaRapida

**🔹** **UPDATE**

UPDATE productos SET precio = 7.00 WHERE id_producto = 1;

**🔹** **DELETE**

DELETE FROM pedidos WHERE id_pedido = 3;

**🔹** **ALTER TABLE**

ALTER TABLE clientes ADD direccion VARCHAR(100);

🏨 9. BASE DE DATOS: GestionHotelera

**🔹** **UPDATE**

UPDATE habitaciones SET precio_noche = 90 WHERE id_habitacion = 2;

**🔹** **DELETE**

DELETE FROM reservas WHERE id_reserva = 1;

**🔹** **ALTER TABLE**

ALTER TABLE clientes ADD dni VARCHAR(20);

🛒 10. BASE DE DATOS: TiendaOnline

**🔹** **UPDATE**

UPDATE productos SET precio = 800 WHERE id_producto = 1;

**🔹** **DELETE**

DELETE FROM detalle_pedido WHERE id_detalle = 2;

**🔹** **ALTER TABLE**

ALTER TABLE categorias ADD descripcion VARCHAR(100);

EJERCICIOS CON FUNCIONES Y PROCEDIMIENTOS

*-- 1.7.5. Funciones de texto*

*-- Convertir a mayúsculas*

**SELECT** **UPPER**(nombre)

**FROM** clientes;

*-- Convertir a minúsculas*

**SELECT** **LOWER**(nombre)

**FROM** clientes;

*-- Longitud de una cadena*

**SELECT** nombre, **LENGTH**(nombre)

**FROM** clientes;

*-- Concatenar textos*

**SELECT** **CONCAT**(nombre, ' - ', clientes.telefono)

**FROM** clientes;

*-- 1.7.6. Funciones numéricas*

**SELECT** **ROUND**(149.987, 2);

*-- Resultado: 149.99*

**SELECT** **ABS**(-25);

Resultado: 25

*-- --* *formatear*

**SELECT** **FORMAT**(10.345,2)

*-- 1.7.7.* *Funciones de fecha*

**SELECT** **CURRENT_DATE**;

**SELECT** **YEAR**(pedidos.fecha)

**FROM** pedidos;

**SELECT** **MONTH**(fecha)

**FROM** pedidos;

**SELECT** **DAY**(fecha)

**FROM** pedidos;

*-- Dependiendo del SGBD, algunas funciones cambian ligeramente*

Aprendiendo a programar

🧩 SESIÓN 1: ¿Qué es una función?

**💡** **Explicación simple**

“Una función recibe un dato y devuelve un resultado”

**🧪** **Ejemplo básico**

DELIMITER //  CREATE FUNCTION doble(numero INT) RETURNS INT DETERMINISTIC BEGIN     RETURN numero * 2; END //  DELIMITER ;

**▶️** **Uso**

SELECT doble(5);

**🎯** **Ejercicio alumno**

👉 Crear una función que:

- Reciba un número 

- Devuelva el triple 

🧩 SESIÓN 2: Función con tablas

**💡** **Ejemplo**

DELIMITER //  CREATE FUNCTION precio_con_iva(precio DECIMAL(10,2)) RETURNS DECIMAL(10,2) DETERMINISTIC BEGIN     RETURN precio * 1.21; END //  DELIMITER ;

**▶️** **Uso**

SELECT nombre, precio, precio_con_iva(precio) FROM productos;

**🎯** **Ejercicio alumno**

👉 Crear función:

- Recibe precio 

- Devuelve precio con descuento del 10% 

🔁 SESIÓN 3: ¿Qué es un procedimiento?

**💡** **Explicación simple**

“Un procedimiento hace cosas, pero no devuelve un valor directamente”

**🧪** **Ejemplo básico**

DELIMITER //  CREATE PROCEDURE mostrar_clientes() BEGIN     SELECT * FROM clientes; END //  DELIMITER ;

**▶️** **Uso**

CALL mostrar_clientes();

**🎯** **Ejercicio alumno**

👉 Crear procedimiento:

- Que muestre todos los productos 

🔄 SESIÓN 4: Procedimientos con parámetros

**🧪** **Ejemplo**

DELIMITER //  CREATE PROCEDURE buscar_cliente(id INT) BEGIN     SELECT * FROM clientes     WHERE id_cliente = id; END //  DELIMITER ;

**▶️** **Uso**

CALL buscar_cliente(1);

Ejercicios de clase

1) BASE DE DATOS TiendaPc

**Función 1: calcular IVA de un precio**

DELIMITER //  CREATE FUNCTION iva_producto(precio DECIMAL(10,2)) RETURNS DECIMAL(10,2) DETERMINISTIC BEGIN     RETURN precio * 1.21; END //  DELIMITER ;

Uso:

SELECT nombre, precio, iva_producto(precio) AS precio_con_iva FROM productos;

**Procedimiento 1: mostrar todos los clientes**

DELIMITER //  CREATE PROCEDURE mostrar_clientes() BEGIN     SELECT * FROM clientes; END //  DELIMITER ;

Uso:

CALL mostrar_clientes();

**Procedimiento 2: buscar un producto por id**

DELIMITER //  CREATE PROCEDURE buscar_producto(IN p_id INT) BEGIN     SELECT *      FROM productos     WHERE id_producto = p_id; END //  DELIMITER ;

Uso:

CALL buscar_producto(1);

2) BASE DE DATOS Biblioteca

**Función 1: antigüedad de un libro**

DELIMITER //  CREATE FUNCTION antiguedad_libro(anio INT) RETURNS INT DETERMINISTIC BEGIN     RETURN 2026 - anio; END //  DELIMITER ;

Uso:

SELECT titulo, anio_publicacion, antiguedad_libro(anio_publicacion) AS antiguedad FROM libros;

**Procedimiento 1: mostrar autores**

DELIMITER //  CREATE PROCEDURE mostrar_autores() BEGIN     SELECT * FROM autores; END //  DELIMITER ;

Uso:

CALL mostrar_autores();

**Procedimiento 2: mostrar préstamos de un libro**

DELIMITER //  CREATE PROCEDURE buscar_prestamo_libro(IN p_id_libro INT) BEGIN     SELECT *     FROM prestamos     WHERE id_libro = p_id_libro; END //  DELIMITER ;

Uso:

CALL buscar_prestamo_libro(1);

3) BASE DE DATOS fincasImperator

**Función 1: sumar recargo al recibo**

DELIMITER //  CREATE FUNCTION recibo_con_recargo(recibo DECIMAL(10,2)) RETURNS DECIMAL(10,2) DETERMINISTIC BEGIN     RETURN recibo + 5; END //  DELIMITER ;

Uso:

SELECT recibo, recibo_con_recargo(recibo) AS total_recargo FROM pagos;

**Procedimiento 1: mostrar comunidades**

DELIMITER //  CREATE PROCEDURE mostrar_comunidades() BEGIN     SELECT * FROM comunidad; END //  DELIMITER ;

Uso:

CALL mostrar_comunidades();

**Procedimiento 2: buscar propietarios de una comunidad**

DELIMITER //  CREATE PROCEDURE propietarios_comunidad(IN p_id_comunidad INT) BEGIN     SELECT *     FROM propietarios     WHERE id_comunidad = p_id_comunidad; END //  DELIMITER ;

Uso:

CALL propietarios_comunidad(1);

4) BASE DE DATOS petimperator

**Función 1: precio duplicado**

DELIMITER //  CREATE FUNCTION doble_precio(precio DECIMAL(10,2)) RETURNS DECIMAL(10,2) DETERMINISTIC BEGIN     RETURN precio * 2; END //  DELIMITER ;

Uso:

SELECT descripcion_trabajo, precio, doble_precio(precio) AS precio_doble FROM pagos;

**Procedimiento 1: mostrar mascotas**

DELIMITER //  CREATE PROCEDURE mostrar_mascotas() BEGIN     SELECT * FROM mascota; END //  DELIMITER ;

Uso:

CALL mostrar_mascotas();

**Procedimiento 2: buscar mascotas de un dueño**

DELIMITER //  CREATE PROCEDURE mascotas_dueno(IN p_id_dueno INT) BEGIN     SELECT *     FROM mascota     WHERE id_dueno = p_id_dueno; END //  DELIMITER ;

Uso:

CALL mascotas_dueno(2);

5) BASE DE DATOS asesoriaImperator

**Función 1: aplicar descuento**

DELIMITER //  CREATE FUNCTION descuento_servicio(precio DECIMAL(10,2)) RETURNS DECIMAL(10,2) DETERMINISTIC BEGIN     RETURN precio - (precio * 0.20); END //  DELIMITER ;

Uso:

SELECT descripcion, precio, descuento_servicio(precio) AS precio_descuento FROM servicios;

**Procedimiento 1: mostrar clientes**

DELIMITER //  CREATE PROCEDURE mostrar_clientes_asesoria() BEGIN     SELECT * FROM clientes; END //  DELIMITER ;

Uso:

CALL mostrar_clientes_asesoria();

**Procedimiento 2: buscar facturas de un cliente**

DELIMITER //  CREATE PROCEDURE facturas_cliente(IN p_id_cliente INT) BEGIN     SELECT *     FROM facturas     WHERE id_cliente = p_id_cliente; END //  DELIMITER ;

Uso:

CALL facturas_cliente(1);

6) BASE DE DATOS Cine

**Función 1: duración en horas aproximadas**

DELIMITER //  CREATE FUNCTION duracion_horas(minutos INT) RETURNS DECIMAL(10,2) DETERMINISTIC BEGIN     RETURN minutos / 60; END //  DELIMITER ;

Uso:

SELECT titulo, duracion, duracion_horas(duracion) AS horas FROM peliculas;

**Procedimiento 1: mostrar películas**

DELIMITER //  CREATE PROCEDURE mostrar_peliculas() BEGIN     SELECT * FROM peliculas; END //  DELIMITER ;

Uso:

CALL mostrar_peliculas();

**Procedimiento 2: entradas de un cliente**

DELIMITER //  CREATE PROCEDURE entradas_cliente(IN p_id_cliente INT) BEGIN     SELECT *     FROM entradas     WHERE id_cliente = p_id_cliente; END //  DELIMITER ;

Uso:

CALL entradas_cliente(1);

7) BASE DE DATOS Gimnasio

**Función 1: edad dentro de 5 años**

DELIMITER //  CREATE FUNCTION edad_futura(edad INT) RETURNS INT DETERMINISTIC BEGIN     RETURN edad + 5; END //  DELIMITER ;

Uso:

SELECT nombre, edad, edad_futura(edad) AS edad_en_5_anios FROM clientes;

**Procedimiento 1: mostrar actividades**

DELIMITER //  CREATE PROCEDURE mostrar_actividades() BEGIN     SELECT * FROM actividades; END //  DELIMITER ;

Uso:

CALL mostrar_actividades();

**Procedimiento 2: inscripciones de un cliente**

DELIMITER //  CREATE PROCEDURE inscripciones_cliente(IN p_id_cliente INT) BEGIN     SELECT *     FROM inscripciones     WHERE id_cliente = p_id_cliente; END //  DELIMITER ;

Uso:

CALL inscripciones_cliente(1);

8) BASE DE DATOS PedidosComidaRapida

**Función 1: precio con IVA**

DELIMITER //  CREATE FUNCTION precio_iva(precio DECIMAL(10,2)) RETURNS DECIMAL(10,2) DETERMINISTIC BEGIN     RETURN precio * 1.21; END //  DELIMITER ;

Uso:

SELECT nombre, precio, precio_iva(precio) AS precio_con_iva FROM productos;

**Procedimiento 1: mostrar pedidos**

DELIMITER //  CREATE PROCEDURE mostrar_pedidos() BEGIN     SELECT * FROM pedidos; END //  DELIMITER ;

Uso:

CALL mostrar_pedidos();

**Procedimiento 2: pedidos de un cliente**

DELIMITER //  CREATE PROCEDURE pedidos_cliente(IN p_id_cliente INT) BEGIN     SELECT *     FROM pedidos     WHERE id_cliente = p_id_cliente; END //  DELIMITER ;

Uso:

CALL pedidos_cliente(2);

9) BASE DE DATOS GestionHotelera

**Función 1: precio para 3 noches**

DELIMITER //  CREATE FUNCTION tres_noches(precio DECIMAL(10,2)) RETURNS DECIMAL(10,2) DETERMINISTIC BEGIN     RETURN precio * 3; END //  DELIMITER ;

Uso:

SELECT numero, precio_noche, tres_noches(precio_noche) AS total_3_noches FROM habitaciones;

**Procedimiento 1: mostrar habitaciones**

DELIMITER //  CREATE PROCEDURE mostrar_habitaciones() BEGIN     SELECT * FROM habitaciones; END //  DELIMITER ;

Uso:

CALL mostrar_habitaciones();

**Procedimiento 2: reservas de un cliente**

DELIMITER //  CREATE PROCEDURE reservas_cliente(IN p_id_cliente INT) BEGIN     SELECT *     FROM reservas     WHERE id_cliente = p_id_cliente; END //  DELIMITER ;

Uso:

CALL reservas_cliente(1);

10) BASE DE DATOS TiendaOnline

**Función 1: precio para 3 unidades**

DELIMITER //  CREATE FUNCTION precio_tres_unidades(precio DECIMAL(10,2)) RETURNS DECIMAL(10,2) DETERMINISTIC BEGIN     RETURN precio * 3; END //  DELIMITER ;

Uso:

SELECT nombre, precio, precio_tres_unidades(precio) AS total_3_unidades FROM productos;

**Procedimiento 1: mostrar productos**

DELIMITER //  CREATE PROCEDURE mostrar_productos_online() BEGIN     SELECT * FROM productos; END //  DELIMITER ;

Uso:

CALL mostrar_productos_online();

**Procedimiento 2: detalle de un pedido**

DELIMITER //  CREATE PROCEDURE detalle_de_pedido(IN p_id_pedido INT) BEGIN     SELECT *     FROM detalle_pedido     WHERE id_pedido = p_id_pedido; END //  DELIMITER ;

Uso:

CALL detalle_de_pedido(1);

