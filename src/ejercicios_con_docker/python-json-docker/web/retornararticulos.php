<?php
// Indicar al navegador/cliente que la respuesta es JSON
header('Content-Type: application/json; charset=utf-8');

// Leer las variables de entorno inyectadas por Docker Compose
$host     = getenv('DB_HOST');
$port     = getenv('DB_PORT');
$dbname   = getenv('DB_NAME');
$user     = getenv('DB_USER');
$password = getenv('DB_PASSWORD');

try {
    // Construir el DSN de PostgreSQL para PDO
    $dsn = "pgsql:host=$host;port=$port;dbname=$dbname";

    // Crear la conexión con opciones recomendadas
    $conexion = new PDO($dsn, $user, $password, [
        PDO::ATTR_ERRMODE            => PDO::ERRMODE_EXCEPTION,
        PDO::ATTR_DEFAULT_FETCH_MODE => PDO::FETCH_ASSOC,
    ]);

    // Consultar los artículos ordenados por código
    $stmt = $conexion->query(
        'SELECT codigo, descripcion, precio FROM articulos ORDER BY codigo'
    );

    // Obtener todas las filas como array asociativo
    $resultado = $stmt->fetchAll();

    // Devolver el JSON
    echo json_encode($resultado, JSON_UNESCAPED_UNICODE);

} catch (PDOException $e) {
    // Si algo falla, devolver un JSON de error con código HTTP 500
    http_response_code(500);
    echo json_encode([
        'error'   => 'Error al conectar o consultar la base de datos',
        'detalle' => $e->getMessage(),
    ], JSON_UNESCAPED_UNICODE);
}