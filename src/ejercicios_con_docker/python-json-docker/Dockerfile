FROM php:8.3-apache

# Instalar la librería cliente de PostgreSQL (necesaria para compilar la extensión)
RUN apt-get update && apt-get install -y libpq-dev \
    && docker-php-ext-install pdo_pgsql pgsql \
    && apt-get clean && rm -rf /var/lib/apt/lists/*

# (Opcional) Habilitar mod_rewrite si más adelante quieres rutas amigables
RUN a2enmod rewrite