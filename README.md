# Sistema de Ventas

Trabajo Práctico Final de Python Intermedio.  
Alumno: Nuñez Cristian Ricardo  
Profesor: Roman Gabriel Sebastian.

## ¿De qué trata?

Es un programa para registrar ventas de un negocio de venta de cubiertas y autopartes para autos nacionales e importados  . Tiene dos partes:

- **El servidor**, que guarda y maneja los datos (clientes, productos y ventas).
- **La ventana**, que es lo que se ve y se usa en la computadora.

Con el programa se puede:

- Cargar clientes y productos.
- Armar una venta: elegir un cliente, elegir productos y confirmar.
- Ver cómo baja el stock cuando se vende algo.

## Qué necesitás

- Windows
- Python instalado
- Visual Studio Code (o cualquier terminal)

## Cómo instalarlo

Abrí una terminal dentro de la carpeta del proyecto y escribí estos comandos, uno por uno:

1. Crear el entorno virtual:		py -m venv .venv
2. Activarlo:		.\.venv\Scripts\Activate.ps1(Si da error de permisos, primero escribí: `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned`)
3. Instalar lo que necesita el programa:		pip install -r requirements.txt


## Cómo usarlo

Hay que abrir **dos terminales**, y en las dos hay que activar el entorno (paso 2 de arriba).

**Terminal 1 – el servidor:**

```
py main.py
```

Se tiene que quedar abierta mientras usás el programa.  
  

La API es `http://127.0.0.1:8000`, y `/docs` es una página que FastAPI genera sola para mostrar y probar sus endpoints.

- **`http://127.0.0.1:8000`** es la dirección base del servidor. La ventana le pide datos a esa dirección con rutas como `/customers/search` o `/products/search`.
- **`http://127.0.0.1:8000/docs`** es la documentación interactiva (Swagger). Ahí ves todos los endpoints y podés probarlos desde el navegador, sin programar.


  


**Terminal 2 – la ventana:**

```
py run_gui.py
```

## Cómo se usa la ventana

A la izquierda hay un menú con cuatro opciones:

- **Clientes:** agregar clientes (nombre, email y teléfono).
- **Productos:** agregar productos (nombre, precio y stock).
- **Nueva venta:** armar una venta.
- **Historial de ventas:** ver todas las ventas hechas y anular una si fue un error.

Para empezar, primero cargá un cliente y algunos productos.

## Cómo hacer una venta

1. Escribí el **email del cliente** y apretá "Buscar" (o Enter). Si existe, aparece en verde con su nombre y estado. Si no existe, aparece un aviso.
2. Escribí el **nombre del producto** (alcanza con una parte, por ejemplo "mesa") y apretá "Buscar".3. Si hay un solo producto, se selecciona solo.
4. Si hay varios, aparece una lista y elegís uno.
5. Se muestra el precio y el stock disponible. Escribí la **cantidad** y apretá "Agregar al carrito".
6. Cuando termines, apretá "Confirmar venta".


Si pedís más cantidad de la que hay en stock, el programa avisa y no deja agregar.

## Cómo ver el historial y anular una venta

1. Entrá a **Historial de ventas**. A la izquierda aparece la lista de ventas.
2. Hacé clic en una venta: a la derecha se ve el cliente, la fecha, qué productos se vendieron, cuántos y el total.
3. Si fue un error, apretá **Anular venta** y confirmá. El stock de los productos vuelve a como estaba.


La venta anulada no se borra: queda en la lista marcada como **ANULADA**, para que quede registro. Una venta anulada no se puede anular otra vez.

## Cómo probar que todo anda (tests)

Hice pruebas automáticas que revisan la búsqueda de clientes y productos, las ventas, el stock y la anulación. Se hacen con una base de datos de prueba, así que no tocan tus datos reales.

Con el entorno activado:

```
pip install -r requirements-dev.txt  
pytest
```

Si todo está bien, aparece algo como `15 passed`.

## Lo que pedía la consigna (Pauta Desafío)

En vez de usar listas desplegables, la consigna pedía buscadores:

- **Requerimiento A (cliente):** se busca por email. Si existe, se muestran sus datos. Si no, avisa sin que se cierre el programa.
- **Requerimiento B (producto):** se busca por una parte del nombre. Muestra el número, el precio y el stock antes de pedir la cantidad.

## Cómo armé el proyecto (paso a paso)

### 1. Primero, la carpeta y el entorno

Creé la carpeta `proyecto_tp` y dentro el entorno virtual (`.venv`). Es como una caja aparte donde se instalan las herramientas que usa solo este proyecto, para no mezclarlas con otras cosas de la compu.

### 2. Después, la lista de herramientas (`requirements.txt`)

Es un archivo de texto con los nombres de lo que el programa necesita instalar para funcionar. Así, quien lo descargue solo tiene que correr un comando y se instala todo junto.

### 3. Luego, la base de datos

Es donde se guarda la información para que no se pierda al cerrar el programa. Tiene cuatro tablas:

- **Clientes**
- **Productos**
- **Ventas** (una por cada venta que se hace)
- **Detalle de ventas** (qué productos y cuántos tuvo cada venta)

### 4. Después, el servidor (carpeta `app/`)

Es la parte que no se ve. Recibe los pedidos de la ventana, trabaja con la base de datos y devuelve la respuesta. La dividí en carpetas, cada una con una tarea:


| Carpeta        | Qué hace                                                                                                |
|----------------|----------------------------------------------------------------------------------------------------------|
| `models/`      | Habla con la base de datos: guarda y busca datos.                                                        |
| `views/`       | Define cómo tiene que venir cada dato (por ejemplo, que el precio sea un número).                      |
| `controllers/` | Decide qué hacer: si algo está mal o no existe, avisa con un mensaje.                                  |
| `routes/`      | Son las "direcciones" a las que la ventana le pide cosas (buscar cliente, buscar producto, crear venta). |
| `database.py`  | Arma la conexión y crea las tablas.                                                                     |


Y en la carpeta principal está `main.py`, que es el que prende el servidor.

### 5. Por último, la ventana (carpeta `frontend/`)

Es la parte que se ve y se usa. También la dividí por tareas:


| Carpeta o archivo | Qué hace                                                                                          |
|-------------------|----------------------------------------------------------------------------------------------------|
| `services/`       | Le pide al servidor los datos que necesita la ventana.                                             |
| `components/`     | Piezas que se repiten: el menú de la izquierda, el buscador con botón y los mensajes de colores. |
| `views/`          | Las pantallas: Nueva venta, Historial de ventas, Clientes y Productos.                             |
| `config.py`       | Datos generales, como la dirección del servidor y los colores.                                    |
| `app.py`          | La ventana principal: junta el menú con las pantallas y cambia entre ellas.                       |


Y en la carpeta principal está `run_gui.py`, que solo abre la ventana.

### 6. Después, las pruebas (carpeta `tests/`)

Escribí pruebas automáticas para comprobar que el servidor hace lo que tiene que hacer sin tener que probar todo a mano cada vez.

### 7. Cierre

Agregué el archivo `.gitignore` (para no subir a GitHub cosas que no hacen falta, como el entorno virtual) y este `README.md`.

## Resumen de la estructura

```
proyecto_tp/  
├── app/               → el servidor (lo que no se ve)  
│   ├── models/        → guarda y busca datos  
│   ├── views/         → reglas de cómo vienen los datos  
│   ├── controllers/   → decide qué hacer y avisa errores  
│   ├── routes/        → las direcciones a las que se piden cosas  
│   └── database.py    → conexión y tablas  
├── frontend/          → la ventana (lo que se ve)  
│   ├── components/    → piezas que se repiten  
│   ├── services/      → pide datos al servidor  
│   ├── views/         → las pantallas  
│   ├── config.py      → datos generales  
│   └── app.py         → la ventana principal  
├── tests/             → pruebas automáticas  
├── main.py            → prende el servidor  
├── run_gui.py         → abre la ventana  
├── mamba.db           → la base de datos  
├── requirements.txt   → lo que hay que instalar  
└── requirements-dev.txt → lo que hace falta solo para las pruebas
```

## Si algo no anda

- **"No se pudo conectar con el servidor":** falta abrir la Terminal 1 con `py main.py`.
- **"No module named ...":** falta activar el entorno virtual o hacer el paso 3 de la instalación.
- **No encuentra al cliente:** revisá que el email esté escrito igual que cuando lo cargaste.

 
