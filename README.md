# Examen Flask Pizzería

Aplicación web con Flask para registrar pedidos de una pizzería y consultar ventas por día o mes.

## Tecnologías
- Flask
- Flask-WTF
- Flask-SQLAlchemy
- Flask-Migrate
- Jinja2
- Flowbite + Tailwind (CDN)
- MySQL

## Funcionalidades
- Registro de pedidos con datos del cliente.
- Detalle temporal de pizzas con acciones:
  - Agregar pizza
  - Eliminar pizza
  - Limpiar captura
  - Cancelar pedido
  - Confirmar y registrar pedido
- Cálculo de precios por:
  - Tamaño de pizza
  - Ingredientes seleccionados (suma de extras por pizza)
- Consulta de ventas:
  - Mostrar todas (sin filtros)
  - Filtrar por día de la semana
  - Filtrar por mes
  - Borrar filtro
- Vista de detalle de cada venta.

## Estructura principal
```text
app/
  __init__.py
  extensions.py
  forms.py
  models.py
  pricing.py
  pedidos/
    __init__.py
    routes.py
  ventas/
    __init__.py
    routes.py
  templates/
    base.html
    pedidos/nuevo.html
    ventas/consulta.html
    ventas/detalle.html
config.py
run.py
```

## Requisitos previos
- Python 3.10+
- MySQL en ejecución
- Base de datos creada (por ejemplo `examen_parcial_2`)

## Configuración
1. Crear y activar entorno virtual.
2. Instalar dependencias:
```bash
pip install -r requirements.txt
```
3. Crear archivo `.env` en la raíz del proyecto:
```env
DB_USER=tu_usuario
DB_PASSWORD=tu_password
DB_HOST=127.0.0.1
DB_PORT=3306
DB_NAME=examen_parcial_2
SECRET_KEY=clave_secreta
```

## Migraciones
Si necesitas crear/aplicar migraciones:
```bash
flask db migrate -m "descripcion"
flask db upgrade
```

## Ejecutar el proyecto
```bash
python run.py
```

La app inicia en:
- `http://127.0.0.1:5000/`

## Rutas relevantes
- `/pedidos/nuevo` Registrar pedido
- `/ventas/consulta` Consultar ventas
- `/ventas/<pedido_id>` Ver detalle de venta

## Documento de requerimientos
Se incluye resumen de requerimientos en:
- `docs/requerimientos.md`
