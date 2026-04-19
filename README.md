# Arena de Gatos

Tienda web desarrollada en PHP para la venta de arena para gatos. El proyecto incluye catalogo de productos, carrito de compras, registro e inicio de sesion de clientes, recuperacion de contrasena, integracion de pagos con PayPal y envio de correos mediante PHPMailer.

## Descripcion

`Arena de Gatos` es un e-commerce orientado a productos sanitarios para gatos. La aplicacion combina una vitrina comercial con un flujo de compra completo:

- pagina de inicio con enfoque comercial
- listado de productos obtenido desde base de datos
- vista de detalles por producto
- carrito de compras basado en sesion
- autenticacion de usuarios
- activacion de cuenta por correo
- proceso de pago con PayPal
- historial y detalle de compras

La interfaz esta construida con HTML, CSS y JavaScript vanilla, mientras que la logica del negocio y el acceso a datos estan implementados en PHP con PDO.

## Caracteristicas principales

- Catalogo dinamico de productos cargado desde MySQL.
- Carrito de compras con agregado, actualizacion de cantidades y eliminacion de productos mediante peticiones `fetch()`.
- Generacion de token de integridad para validar operaciones del carrito.
- Registro de clientes con validaciones de usuario y correo.
- Inicio de sesion con contrasenas cifradas mediante `password_hash()` y validacion con `password_verify()`.
- Activacion de cuenta por enlace enviado por correo electronico.
- Recuperacion y restablecimiento de contrasena.
- Integracion con PayPal para capturar pagos.
- Registro de compras y detalle de productos comprados.
- Historial de compras para usuarios autenticados.
- Paginas informativas como politica de privacidad, terminos y condiciones y seccion institucional.

## Tecnologias utilizadas

- PHP
- MySQL
- PDO
- HTML5
- CSS3
- JavaScript
- PayPal JavaScript SDK
- PHPMailer
- Font Awesome

## Modulos del proyecto

### Frontend

- `index.php`: landing principal del sitio.
- `productos.php`: catalogo de productos.
- `detalles.php`: informacion individual de cada producto.
- `nosotros.php`: pagina institucional.
- `menu.php`: navegacion principal y acceso al carrito y sesion.
- `css/`: hojas de estilo generales, responsive y animaciones.

### Carrito y compra

- `carrito.php`: agrega productos al carrito en sesion.
- `checkout.php`: muestra el resumen del carrito.
- `actualizar_carrito.php`: actualiza cantidades.
- `eliminar_carrito.php`: elimina productos del carrito.
- `pago.php`: genera el flujo de pago con PayPal.
- `captura.php`: procesa la captura del pago.
- `completado.php`: muestra el comprobante final.
- `compras.php` y `compra_detalle.php`: historial y detalle de compras.

### Clientes y autenticacion

- `registro.php`: alta de clientes y usuarios.
- `login.php`: acceso al sistema.
- `logout.php`: cierre de sesion.
- `activa_cliente.php`: activacion de cuenta por token.
- `recupera.php`: solicitud de recuperacion de contrasena.
- `reset_password.php`: cambio de contrasena.
- `clienteAjax.php`: validaciones asincronas de usuario y correo.
- `clienteFunciones.php`: funciones auxiliares para usuarios, tokens y autenticacion.

### Configuracion e integraciones

- `config/database.php`: conexion a la base de datos.
- `config/config.php`: constantes globales, PayPal, correo y sesion.
- `Mailer.php`: wrapper para envio de correos con PHPMailer.
- `phpmailer/`: libreria de correo incluida en el proyecto.

## Flujo general de uso

1. El usuario navega por la pagina principal y el catalogo.
2. Agrega productos al carrito desde el listado.
3. Revisa el resumen del pedido en `checkout.php`.
4. Si no ha iniciado sesion, accede o crea una cuenta.
5. El sistema puede enviar un correo para activar la cuenta.
6. El usuario completa el pago mediante PayPal.
7. La compra se registra y luego se muestra el comprobante final.
8. El cliente puede revisar sus compras desde su cuenta.

## Estructura del proyecto

```text
Arena-de-gatos/
|-- config/
|   |-- config.php
|   `-- database.php
|-- css/
|-- images/
|-- img/
|-- phpmailer/
|-- Mailer.php
|-- index.php
|-- productos.php
|-- detalles.php
|-- carrito.php
|-- checkout.php
|-- pago.php
|-- captura.php
|-- completado.php
|-- login.php
|-- registro.php
|-- clienteFunciones.php
`-- ...
```

## Requisitos

- PHP 8.x o compatible con PDO MySQL
- Servidor local como XAMPP, WAMP o Laragon
- MySQL o MariaDB
- Conexion a internet para cargar el SDK de PayPal y Font Awesome
- Cuenta SMTP valida para el envio de correos
- Credenciales de PayPal para pruebas o produccion

## Instalacion local

1. Copia el proyecto dentro de tu servidor local, por ejemplo en `htdocs` si usas XAMPP.
2. Crea una base de datos en MySQL.
3. Importa las tablas necesarias del proyecto o crealas manualmente si aun no tienes el script SQL.
4. Revisa y ajusta la conexion en `config/database.php`.
5. Revisa y ajusta las constantes de `config/config.php`.
6. Inicia Apache y MySQL.
7. Abre en el navegador la URL configurada, por ejemplo:

```text
http://localhost/Arena-para-gatos
```

## Configuracion importante

Antes de ejecutar el proyecto, revisa estos valores:

- Conexion a base de datos en `config/database.php`.
- URL base del proyecto en `SITE_URL`.
- Credenciales de PayPal en `CLIENT_ID`.
- Moneda y simbolos en `CURRENCY` y `MONEDA`.
- Configuracion SMTP en `MAIL_HOST`, `MAIL_USER`, `MAIL_PASS` y `MAIL_PORT`.
- Clave usada para validar el carrito en `KEY_TOKEN`.

## Base de datos

Segun el codigo del proyecto, la aplicacion utiliza al menos las siguientes tablas:

- `producto`
- `clientes`
- `usuarios`
- `compra`
- `detalle_compra`

El repositorio no incluye un archivo SQL visible en la raiz, por lo que la estructura debe importarse desde una copia local o reconstruirse a partir de los modulos existentes.

## Notas de funcionamiento

- El carrito se almacena en `$_SESSION`.
- Los productos se consultan directamente desde la tabla `producto`.
- Los montos del pago se convierten de CLP a USD antes de enviarse a PayPal.
- La interfaz utiliza estilos propios distribuidos en varios archivos CSS.
- PHPMailer ya viene incluido dentro del proyecto.

## Posibles mejoras

- Mover credenciales sensibles a variables de entorno.
- Separar logica de negocio y vistas para mejorar el mantenimiento.
- Agregar migraciones o un archivo SQL oficial de la base de datos.
- Incorporar validaciones y sanitizacion adicionales.
- Mejorar la organizacion del frontend y reutilizacion de componentes.
- Agregar pruebas y documentacion tecnica mas detallada.

## Estado del proyecto

El proyecto se encuentra orientado a un entorno academico o de practica avanzada de comercio electronico en PHP. Ya implementa funcionalidades reales de una tienda online y puede servir como base para seguir evolucionando una plataforma de ventas.
