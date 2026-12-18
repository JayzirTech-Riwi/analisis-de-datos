from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field, field_validator
from datetime import datetime
from enum import Enum

products = [
    {
        "id": 1,
        "nombre": "Laptop Gamer",
        "precio": 1200.50,
        "categoria": "Tecnologia",
        "stock": 15
    },
    {
        "id": 2,
        "nombre": "Mouse Inalambrico",
        "precio": 25.99,
        "categoria": "Accesorios",
        "stock": 50
    },
    {
        "id": 3,
        "nombre": "Teclado Mecanico RGB",
        "precio": 85.00,
        "categoria": "Accesorios",
        "stock": 30
    },
    {
        "id": 4,
        "nombre": "Monitor 24 pulgadas",
        "precio": 180.00,
        "categoria": "Tecnologia",
        "stock": 20
    },
    {
        "id": 5,
        "nombre": "Audifonos Bluetooth",
        "precio": 45.50,
        "categoria": "Accesorios",
        "stock": 40
    },
    {
        "id": 6,
        "nombre": "Silla Ergonomica de Oficina",
        "precio": 220.00,
        "categoria": "Mobiliario",
        "stock": 10
    },
    {
        "id": 7,
        "nombre": "Disco Duro Externo 1TB",
        "precio": 65.00,
        "categoria": "Tecnologia",
        "stock": 25
    },
    {
        "id": 8,
        "nombre": "Hub USB-C Multipuerto",
        "precio": 30.00,
        "categoria": "Accesorios",
        "stock": 60
    },
    {
        "id": 9,
        "nombre": "Webcam HD 1080p",
        "precio": 50.00,
        "categoria": "Tecnologia",
        "stock": 35
    },
    {
        "id": 10,
        "nombre": "Impresora Multifuncional",
        "precio": 140.00,
        "categoria": "Tecnologia",
        "stock": 12
    }
]

clients = []

categorias_unicas = {p["categoria"] for p in products}
CategoriaEnum = Enum("CategoriaEnum", {cat.upper(): cat for cat in categorias_unicas})

class class_product(BaseModel):
    nombre: str = Field(min_length=3)
    precio: float
    categoria: CategoriaEnum
    descripcion: str | None=None
    stock: int
    sku: str = Field(
        pattern=r"^[A-Z]{3}-\d{4}$", 
        description="Formato requerido: 3 letras mayúsculas, un guion y 4 números (Ej: TEC-0001)"
    )

class class_client(BaseModel):
    nombre: str = Field(min_length=3)
    email: str
    
    @field_validator("nombre")
    @classmethod
    def format_nombre(cls, value: str) -> str:
        return value.strip().title()
    
    @field_validator("email")
    @classmethod
    def normalize_email(cls, value: str) -> str:
        cleaned_email = value.replace(" ", "").strip().lower()
        
        if "@" not in cleaned_email:
            raise ValueError("El correo electrónico debe contener un '@' válido.")
            
        return cleaned_email
    
nombres_unicos = {p["nombre"] for p in products}
NombreEnum = Enum(
    "NombreEnum", 
    [(name.replace(" ", "_").upper(), name) for name in nombres_unicos]
)

class class_OrderItem(BaseModel):
    nombre: NombreEnum
    cantidad: int = Field(gt=0, description="La cantidad debe ser mayor a 0")
    unit_price: float = Field(gt=0, description="El precio unitario debe ser mayor a 0")
    
class class_Order(BaseModel):
    client_info: client
    items: list[class_OrderItem] = Field(min_length=1, description="Debe incluir al menos un ítem")
    
    @field_validator("items")
    @classmethod
    def validate_no_duplicate_products(cls, items: list[class_OrderItem]) -> list[class_OrderItem]:
        seen_names = set()
        for item in items:
            nombre_lower = item.nombre.strip().lower()
            if nombre_lower in seen_names:
                raise ValueError(f"El producto '{item.nombre}' está duplicado en la orden.")
            seen_names.add(nombre_lower)
        return items

app = FastAPI()

@app.get("/healt")
def get_healt():
    return "Operational Application"

@app.get("/")
def get_info():
    info = {
        "Name Store" : "RIWI Store",
        "Version" : 1,
        "Products Quantity" : len(products)
        }
    return info

@app.get("/products")
def get_products(skip: int = 0 ,
                 limit: int = 5,
                 category: str | None = None,
                 busqueda: str | None = None):
    
    filtered_products = products
    
    if category:
        filtered_products = [
            product for product in filtered_products 
            if product["categoria"].lower() == category.lower()
        ]
    
    if busqueda:
        filtered_products = [
            product for product in filtered_products
            if busqueda.lower() in product["nombre"].lower()
        ]
        
    return filtered_products[skip : skip + limit]

@app.get("/products/{product_id}")
def get_product(product_id: int):

    if (product_id <= 0) :
        raise HTTPException(status_code=422, detail=f"The product id must be positive")

    for product in products:
        if product["id"] == product_id:
            return product
            
    raise HTTPException(status_code=404, detail=f"Product not found id *{product_id}*")

@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_item(product: class_product):  
          
    new_product = product.model_dump()
    
    if new_product["precio"] <= 0 :
                raise  HTTPException(status_code=400, detail=f"The product price must be major than 0")
            
    if new_product["stock"] < 0 :
            raise  HTTPException(status_code=400, detail=f"The product price must be 0 or major")
            
            
    new_id = products[-1]["id"] + 1 if products else 1
    
    new_product["id"] = new_id
    new_product["creado_en"] = datetime.now().isoformat()
    
    products.append(new_product)
    
    return new_product

@app.get("/clients")
def get_clients():
    return clients

@app.post("/client")
def create_client(client: class_client):
    new_client = client.model_dump()
    
    new_id = clients[-1]["id"] + 1 if clients else 1
        
    new_client["id"] = new_id
    new_client["creado_en"] = datetime.now().isoformat()
    
    clients=set(client["email"] for client in clients)
    
    if new_client in clients:
        raise ValueError(f"El email '{new_client.email}' ya está registrado.")
    
    clients.append(new_client)
    
    return new_client


