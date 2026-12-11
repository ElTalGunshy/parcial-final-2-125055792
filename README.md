Parcial Final 2 - Manejo Masivo de Datos
Palacios Conejo David Alejandro, matrícula 125055792, grupo IDIA 221
Universidad Politécnica de Querétaro, 10 de diciembre de 2026

Qué es este proyecto
Este repositorio reúne los cuatro trabajos del segundo parcial de Manejo
Masivo de Datos. Cada trabajo está en su propia carpeta y se puede revisar
por separado. El archivo ZIP que se entregó en Classroom contiene exactamente
lo mismo que hay aquí.

Contenido
EC.02.01-examen-pipeline: examen del segundo parcial, un pipeline de datos
contenerizado con Hadoop 3.4.1, MapReduce en streaming, API Flask y
PostgreSQL. La pregunta depende de la matrícula: como termina en 2, es el
ticket promedio por tienda.
EP.02.03-practica-hadoop: PDF con las 9 evidencias de la práctica de Hadoop
3.3.6 en contenedor Debian (grep, allowed, sudoku y wordcount de Romeo y
Julieta).
ED.02.01-dockerfile: Dockerfile del fork de Docker-Python, donde se agregó
EXPOSE 5001 para exponer la app Flask. Repositorio:
https://github.com/ElTalGunshy/Docker-Python
ED.02.02-crud: Dockerfile, init_db.py y .dockerignore del CRUD de Flask
con MySQL. Repositorio: https://github.com/ElTalGunshy/flaskcrud
Despliegue en Railway:
https://flaskcrud-production-c898dcd6.up.railway.app/

Qué se necesita para probarlo
Docker y Docker Compose para correr el examen y los contenedores. Python
3.11 o más reciente con pip para probar la API del examen en local sin
Docker. Para instalar las librerías de Python del examen, desde la raíz de
este repositorio:
pip install -r requirements.txt

Cómo probar cada trabajo
EC.02.01 examen. Primero se genera el dataset con el comando
python generar_dataset.py
El dataset usa la matrícula 125055792 como semilla y tiene 5,000,000 de
registros. Después se levanta todo con
docker compose up --build
Esto inicia Hadoop, PostgreSQL y la API. El trabajo de MapReduce corre
dentro del contenedor de Hadoop y los resultados se cargan en la base de
datos. La API queda en el puerto 8000. Para ver los resultados:
curl http://localhost:8000/resultados
Para ver una tienda en particular:
curl http://localhost:8000/resultados/T001
Los tiempos de la corrida completa y el resto del detalle están en el
README dentro de la carpeta EC.02.01-examen-pipeline.

EP.02.03 práctica de Hadoop. Solo hay que abrir el PDF
Practica_Hadoop_Palacios_Conejo_David_Alejandro.pdf
Ahí vienen las capturas y los resultados de los cuatro ejercicios.

ED.02.01 Dockerfile. Solo hay que revisar el archivo Dockerfile de la
carpeta ED.02.01-dockerfile. El cambio respecto al repositorio del maestro
es la línea EXPOSE 5001. El repositorio completo está en
https://github.com/ElTalGunshy/Docker-Python

ED.02.02 CRUD. Lo más rápido es abrir el despliegue en Railway:
https://flaskcrud-production-c898dcd6.up.railway.app/
Ahí se ve el formulario para agregar contactos y la tabla con los
contactos guardados en MySQL. Para correrlo en local con Docker, desde
el repositorio https://github.com/ElTalGunshy/flaskcrud se construye
la imagen con docker build -t flaskcrud . y se levanta junto a un
MySQL 8 con las variables MYSQL_HOST, MYSQL_PORT, MYSQL_USER,
MYSQL_PASSWORD y MYSQL_DB. Al arrancar, el contenedor crea la base
flaskcrud y la tabla contacts con init_db.py.
