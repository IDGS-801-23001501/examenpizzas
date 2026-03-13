# Requerimientos del Examen - Flask Pizzería

Fuente: `Examen_Flask_Pizzeria_v3.pdf`

## Objetivo
Desarrollar una aplicación web con Flask para registrar pedidos de una pizzería y consultar ventas por día o por mes, usando Flask-WTF, SQLAlchemy y mensajes Flash.

## Datos a capturar

### Cliente
- Nombre completo
- Dirección
- Teléfono
- Fecha de compra (día, mes y año)

### Pizza (por cada renglón del detalle)
- Tamaño
- Ingredientes
- Número de pizzas

## Funcionalidades requeridas
- **Agregar**: añade la pizza seleccionada al detalle y muestra tamaño, ingredientes, cantidad y subtotal.
- **Quitar**: elimina una pizza del detalle temporal (archivo de texto o tabla temporal).
- **Terminar**: calcula total del pedido, muestra mensaje Flash con el importe total y guarda en base de datos.

## Datos mínimos a almacenar en BD
- Nombre del cliente
- Dirección
- Teléfono
- Fecha del pedido
- Total del pedido
- Detalle de pizzas del pedido (para desglose)

## Consulta de ventas
- **Por día**: el usuario ingresa un día de la semana (lunes, martes, etc.) y se muestran ventas de ese día.
- **Por mes**: el usuario ingresa nombre del mes y se muestran ventas de ese mes más el total acumulado.

## Visualización de detalle
Debe poder verse el detalle de una venta específica (pizzas incluidas y desglose).

## Criterios de evaluación relevantes para implementación
- Estructura correcta en Flask
- Formularios con Flask-WTF
- Persistencia con SQLAlchemy
- Lógica de negocio de pedidos
- Consultas por día y por mes
- Interfaz funcional
