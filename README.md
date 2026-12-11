Parcial Final 2 - Manejo Masivo de Datos
Palacios Conejo David Alejandro, matrícula 125055792, grupo IDIA 221
Universidad Politécnica de Querétaro, 10 de diciembre de 2026

Este paquete reúne los cuatro trabajos del segundo parcial.

Contenido

EC.02.01 Examen Segundo Parcial, carpeta EC.02.01-examen-pipeline
Proyecto del pipeline de datos contenerizado con Hadoop 3.4.1, MapReduce en
streaming, API Flask y PostgreSQL. Pregunta por matrícula terminada en 2:
ticket promedio por tienda. Repositorio:
https://github.com/ElTalGunshy/examen-p2-125055792
Para correrlo: generar el dataset con python generar_dataset.py y luego
docker compose up --build. El detalle está en el README de esa carpeta.

EP.02.03 Ejemplos de MapReduce, carpeta EP.02.03-practica-hadoop
PDF con las 9 evidencias de la práctica de Hadoop 3.3.6 en contenedor
Debian: grep, allowed, sudoku y wordcount de Romeo y Julieta.

ED.02.01 Crear Dockerfile y Compose, carpeta ED.02.01-dockerfile
Dockerfile del fork https://github.com/ElTalGunshy/Docker-Python
Se agregó EXPOSE 5001, que era lo que faltaba para exponer la app Flask.

ED.02.02 Contenerizar CRUD en Python, carpeta ED.02.02-crud
Dockerfile, init_db.py y .dockerignore del fork
https://github.com/ElTalGunshy/flaskcrud
Despliegue en Railway:
https://flaskcrud-production-c898dcd6.up.railway.app/
