# 🛒 Solución de Datos para E-commerce

## 📌 Descripción

Este proyecto implementa una solución de datos para el análisis de un **e-commerce**, partiendo de múltiples datasets de origen que presentan problemas de estructura y normalización.

La solución contempla un flujo **ETL (Extract, Transform, Load)** desarrollado en Python, mediante el cual los datos son extraídos, transformados y organizados bajo un modelo dimensional para posteriormente ser almacenados en **PostgreSQL**.

Finalmente, la información es consumida desde **Power BI**, donde se presenta un dashboard interactivo orientado al análisis de ventas, clientes y devoluciones.

### 🔄 Flujo general de la solución

```text
Datasets de origen
       │
       ▼
┌─────────────────┐
│     Python      │
│     Pandas      │
│      ETL        │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Modelo          │
│ dimensional     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│   PostgreSQL    │
│ Base de datos   │
│    analítica    │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│    Power BI     │
│    Dashboard    │
└─────────────────┘
```

---

# 📁 Estructura del proyecto

```text
.
├── .gitignore
├── dashboard.pbix
├── README.md
├── requirements.txt
├── Simulacro_Prueba_Desempeno_RIWI.pdf
│
└── ETL/
    ├── .env
    ├── .env.example
    └── extraction.ipynb
```

### 📄 Descripción de archivos

| Archivo                               | Descripción                                              |
| ------------------------------------- | -------------------------------------------------------- |
| `.gitignore`                          | Archivos y carpetas excluidos del control de versiones.  |
| `dashboard.pbix`                      | Dashboard desarrollado en Power BI.                      |
| `README.md`                           | Documentación y guía de instalación y ejecución.         |
| `requirements.txt`                    | Dependencias necesarias para ejecutar el proyecto.       |
| `Simulacro_Prueba_Desempeno_RIWI.pdf` | Documento con los lineamientos del reto.                 |
| `ETL/.env`                            | Variables de entorno y credenciales de PostgreSQL.       |
| `ETL/.env.example`                    | Plantilla para configurar las variables de entorno.      |
| `ETL/extraction.ipynb`                | Notebook principal encargado de ejecutar el proceso ETL. |

> ⚠️ **Importante:** El archivo `.env` contiene información sensible y no debe ser incluido en el repositorio público. Utilice `.env.example` como plantilla.

---

# 🛠️ Tecnologías utilizadas

* **Python 3.8+**
* **Pandas**
* **KaggleHub**
* **SQLAlchemy**
* **PostgreSQL**
* **pgAdmin**
* **Power BI Desktop**
* **Jupyter Notebook**
* **Git** *(opcional)*

---

# ⚙️ Requisitos del sistema

Antes de ejecutar el proyecto, asegúrese de contar con:

* Python **3.8 o superior**.
* PostgreSQL instalado y funcionando.
* pgAdmin para administrar la base de datos.
* Power BI Desktop.
* Git, en caso de clonar el repositorio.
* Conexión a Internet para la descarga de los datasets mediante KaggleHub.

---

# 🚀 Instalación y configuración

## 1. Clonar o descargar el repositorio

Si utiliza Git:

```bash
git clone <https://github.com/JayzirTech/Performance-Test-1---Data-Analysis.git>
```

Ingrese posteriormente a la carpeta del proyecto:

```bash
cd <Performance-Test-1---Data-Analysis>
```

También puede descargar el repositorio como archivo ZIP y extraerlo en el equipo.

---

## 2. Crear el entorno virtual

Desde la raíz del proyecto ejecute:

### Windows PowerShell

```powershell
python -m venv venv
```

Active el entorno:

```powershell
.\venv\Scripts\Activate
```

### macOS / Linux

```bash
python3 -m venv venv
```

Active el entorno:

```bash
source venv/bin/activate
```

Una vez activado, debería visualizarse el entorno `venv` en la terminal.

---

## 3. Instalar las dependencias

Con el entorno virtual activo, ejecute:

```bash
pip install -r requirements.txt
```

Esto instalará las librerías necesarias para ejecutar el proceso ETL.

---

# 🐘 Configuración de PostgreSQL

## 4. Crear la base de datos analítica

Abra **pgAdmin** y conéctese a su servidor PostgreSQL.

Cree una nueva base de datos vacía, por ejemplo:

```text
ecommerce_analytics
```

La base de datos funciona como un **repositorio analítico** para almacenar la información procesada por el ETL.

> La base de datos no está destinada a operar como un sistema transaccional u operacional del e-commerce.

---

# 🔐 Configuración de variables de entorno

## 5. Crear el archivo `.env`

Dentro de la carpeta `ETL/` encontrará el archivo:

```text
.env.example
```

Realice una copia y renómbrela como:

```text
.env
```

Configure las credenciales correspondientes a su instalación de PostgreSQL:

```env
DB_USER=tu_usuario
DB_PASSWORD=tu_contraseña
DB_HOST=localhost
DB_PORT=5432
DB_NAME=ecommerce_analytics
```

### Ejemplo

```env
DB_USER=postgres
DB_PASSWORD=mi_contraseña
DB_HOST=localhost
DB_PORT=5432
DB_NAME=ecommerce_analytics
```

> 🔒 **Seguridad:** No comparta ni publique el contenido del archivo `.env`, especialmente la contraseña de PostgreSQL.

---

# 🔄 Ejecución del proceso ETL

## 6. Abrir el Notebook

Abra el proyecto utilizando un entorno compatible con Jupyter Notebook, por ejemplo:

* Visual Studio Code
* Jupyter Notebook
* JupyterLab

Abra el archivo:

```text
ETL/extraction.ipynb
```

Asegúrese de seleccionar como kernel el entorno virtual `venv` creado anteriormente.

---

## 7. Ejecutar el ETL

Ejecute las celdas del notebook **de manera secuencial**, desde la primera hasta la última.

El proceso realiza las siguientes etapas:

### 1. Extracción

Los datasets de origen son descargados mediante **KaggleHub**.

```text
Kaggle
  │
  ▼
Archivos CSV
```

### 2. Exploración

Se analiza la estructura de los datasets:

* Columnas.
* Tipos de datos.
* Registros.
* Valores nulos.
* Duplicados.
* Estructura de las fuentes.

### 3. Transformación

Se realizan procesos de limpieza y transformación, entre ellos:

* Tratamiento de valores nulos.
* Normalización de la información.
* Separación de registros de devoluciones.
* Estandarización de datos.
* Organización de entidades.
* Preparación de tablas dimensionales y transaccionales.

### 4. Modelado

La información se organiza en las siguientes tablas:

```text
dim_address
dim_customer_master
dim_product_catalog
dim_order_items
fact_returns
fact_ecommerce_sales
```

### 5. Carga

Finalmente, el proceso utiliza **SQLAlchemy** para conectarse a PostgreSQL y cargar las tablas generadas.

```text
Python / Pandas
       │
       ▼
SQLAlchemy
       │
       ▼
PostgreSQL
```

---

# 🗄️ Modelo de datos

El resultado del proceso ETL corresponde a un modelo orientado al análisis, compuesto por tablas de dimensiones y tablas transaccionales/hechos.

### Dimensiones

```text
dim_address
dim_customer_master
dim_product_catalog
dim_order_items
```

### Tablas de hechos

```text
fact_ecommerce_sales
fact_returns
```

Este modelo permite realizar análisis relacionados con:

* Ventas.
* Productos.
* Clientes.
* Direcciones.
* Pedidos.
* Devoluciones.

Las relaciones entre las tablas pueden establecerse directamente en PostgreSQL mediante **llaves foráneas** o configurarse posteriormente dentro del modelo de Power BI.

---

# 📊 Visualización en Power BI

## 8. Abrir el dashboard

Abra:

```text
dashboard.pbix
```

utilizando **Power BI Desktop**.

---

## 9. Configurar la conexión

Si el archivo requiere actualizar la conexión, configure los parámetros correspondientes al servidor PostgreSQL:

```text
Servidor: localhost
Puerto: 5432
Base de datos: ecommerce_analytics
```

Ingrese las credenciales de PostgreSQL cuando sean solicitadas.

Posteriormente, actualice el modelo mediante:

**Inicio → Actualizar**

---

# 📈 Dashboard

El dashboard permite analizar la información procesada por el ETL y almacenada en PostgreSQL.

Entre los principales análisis se encuentran:

* Indicadores de ventas.
* Comportamiento de clientes.
* Información de productos.
* Análisis de pedidos.
* Devoluciones.
* Métricas generales del e-commerce.

El dashboard permite interactuar con los datos mediante filtros, segmentadores y diferentes visualizaciones.

---

# 🧪 Validación de la solución

Una vez ejecutado el proceso, se recomienda verificar:

### ETL

* [ ] Todas las celdas del notebook se ejecutaron correctamente.
* [ ] Los datasets fueron descargados.
* [ ] No existen errores durante las transformaciones.
* [ ] Las tablas fueron cargadas correctamente.

### PostgreSQL

* [ ] La base de datos fue creada.
* [ ] Las tablas existen.
* [ ] Las tablas contienen registros.
* [ ] Las relaciones fueron configuradas correctamente, si aplica.

### Power BI

* [ ] La conexión a PostgreSQL funciona.
* [ ] El modelo carga correctamente.
* [ ] Las visualizaciones muestran información.
* [ ] Los filtros y segmentadores funcionan correctamente.

---

# 📸 Evidencias

### 1. Base de datos

![alt text](DER.png)

### 2. Ejecución del ETL

![alt text](image.png)

### 4. Dashboard

![alt text](mockup.png)

---

# 🔒 Buenas prácticas

Se recomienda seguir las siguientes prácticas para mantener la solución segura y reproducible:

* No subir el archivo `.env` al repositorio.
* Utilizar `.env.example` para documentar las variables requeridas.
* Trabajar dentro de un entorno virtual de Python.
* Mantener las dependencias actualizadas en `requirements.txt`.
* Ejecutar el notebook en orden secuencial.
* Validar los datos antes y después de la carga en PostgreSQL.
* Mantener separadas las etapas de extracción, transformación y carga.
* Utilizar PostgreSQL como repositorio analítico y Power BI como herramienta de visualización.

---

# 👤 Autor

**Proyecto de análisis de datos — E-commerce**

Desarrollado como solución de procesamiento, modelado y visualización de datos utilizando:

```text
Python → Pandas → SQLAlchemy → PostgreSQL → Power BI
```

---

# 📌 Resumen del proceso

```text
┌──────────────────────┐
│   Datasets de origen │
│       (CSV)          │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│      Extracción      │
│       KaggleHub      │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│    Transformación    │
│ Python + Pandas      │
│ Limpieza + Normaliz. │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│       Modelado       │
│ Dimensiones + Hechos │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│     PostgreSQL       │
│ Repositorio analítico│
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│      Power BI        │
│ Dashboard analítico  │
└──────────────────────┘
```
