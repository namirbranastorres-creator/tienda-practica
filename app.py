from flask import Flask, render_template, abort

app = Flask(__name__)

PRODUCTS = [
    {
        "id": 1,
        "name": "iPhone 16 Pro",
        "category": "Smartphones",
        "brand": "Apple",
        "price": 999990,
        "old_price": 1099990,
        "rating": 4.9,
        "reviews": 128,
        "image": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?auto=format&fit=crop&w=1200&q=85",
        "short": "Potencia profesional, cámara avanzada y pantalla Pro.",
        "description": "Smartphone premium ficticio para nuestra tienda de práctica.",
        "features": [
            "Pantalla OLED de alta resolución",
            "Cámara profesional",
            "Alto rendimiento",
            "Diseño premium",
            "Carga rápida"
        ],
    },
    {
        "id": 2,
        "name": "Gaming Pro Setup",
        "category": "Gaming",
        "brand": "Nexus",
        "price": 1299990,
        "old_price": 1499990,
        "rating": 4.8,
        "reviews": 86,
        "image": "https://images.unsplash.com/photo-1605901309584-818e25960a8f?auto=format&fit=crop&w=1200&q=85",
        "short": "Experiencia gaming completa.",
        "description": "Setup gaming ficticio para practicar nuestra tienda.",
        "features": [
            "Rendimiento alto",
            "Iluminación RGB",
            "Periféricos gaming",
            "Diseño moderno",
            "Ideal para gaming"
        ],
    },
    {
        "id": 3,
        "name": "Smart TV 65 4K",
        "category": "Televisores",
        "brand": "VisionX",
        "price": 649990,
        "old_price": 729990,
        "rating": 4.7,
        "reviews": 64,
        "image": "https://images.unsplash.com/photo-1593359677879-a4bb92f829d1?auto=format&fit=crop&w=1200&q=85",
        "short": "Gran formato 4K para entretenimiento.",
        "description": "Televisor ficticio de gran formato.",
        "features": [
            "Resolución 4K",
            "Pantalla de 65 pulgadas",
            "Smart TV",
            "Modo cine",
            "Diseño delgado"
        ],
    },
    {
        "id": 4,
        "name": "Laptop Pro 15",
        "category": "Computadores",
        "brand": "Vertex",
        "price": 1149990,
        "old_price": 1299990,
        "rating": 4.8,
        "reviews": 91,
        "image": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?auto=format&fit=crop&w=1200&q=85",
        "short": "Productividad, estudio y creatividad.",
        "description": "Laptop ficticia para nuestra tienda de práctica.",
        "features": [
            "Pantalla de alta resolución",
            "Procesador de alto rendimiento",
            "Diseño delgado",
            "Gran autonomía",
            "Ideal para estudio y trabajo"
        ],
    },
]

CATEGORIES = [
    "Smartphones",
    "Gaming",
    "Televisores",
    "Computadores"
]


@app.route("/")
def home():
    return render_template(
        "index.html",
        products=PRODUCTS,
        categories=CATEGORIES
    )


@app.route("/productos")
def products():
    return render_template(
        "products.html",
        products=PRODUCTS,
        categories=CATEGORIES
    )


@app.route("/producto/<int:product_id>")
def product_detail(product_id):
    product = next(
        (p for p in PRODUCTS if p["id"] == product_id),
        None
    )

    if not product:
        abort(404)

    similar = [
        p for p in PRODUCTS
        if p["category"] == product["category"]
        and p["id"] != product_id
    ]

    return render_template(
        "product.html",
        product=product,
        similar=similar
    )


if __name__ == "__main__":
    app.run(debug=True)