from flask import Flask, request
from connection import db
from orders import Order

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = r"sqlite:///C:/Users/sdanihelova/OneDrive - DXC Production/Desktop/Skolenie PYTHON/PyCharm/DuAPIcloud/objednavky"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

from customers import Customer
from orders import Order

# Načítaj všetkých zákazníkov (GET /customers)
@app.route("/customers")
def get_customers():
    customers = Customer.query.all()
    result = []
    for customer in customers:
        result.append({
            "id": customer.id,
            "name": customer.name,
            "email": customer.email
        })
    return result

# Načítaj všetky objednávky (GET /orders)
@app.route("/orders")
def get_orders():
    orders = Order.query.all()
    result = []
    for order in orders:
        result.append({
            "id": order.id,
            "customer_id": order.customer_id,
            "product_name": order.product_name,
            "quantity": order.quantity,
            "order_date":order.order_date
        })
    return result

# Načítaj všetky objednávky konkrétneho zákazníka (GET /customers/<customer_id>/orders)
@app.route("/customers/<int:customer_id>/orders")
def get_customers_orders(customer_id):
    orders = Order.query.filter_by(
        customer_id=customer_id
    ).all()
    result = []
    for order in orders:
        result.append({
            "id": order.id,
            "customer_id": order.customer_id,
            "product_name": order.product_name,
            "quantity": order.quantity,
            "order_date": order.order_date
        })
    return result

# Pridaj novú objednávku zákazníkovi (POST /customers/<customer_id>/orders)
@app.route("/customers/<int:customer_id>/orders", methods=['POST'])
def add_order(customer_id):
    data = request.get_json()
    new_order = Order(
        customer_id=customer_id,
        product_name=data["product_name"],
        quantity=data["quantity"]
    )
    db.session.add(new_order)
    db.session.commit()
    return {
        "message": "Objednávka bola vytvorená"
    }

# Uprav objednávku (PUT /orders/<order_id>)
@app.route("/orders/<int:order_id>", methods=['PUT'])
def put_order(order_id):
    data = request.get_json()
    update_order = Order.query.get(order_id)
    update_order.product_name = data["product_name"]
    update_order.quantity = data["quantity"]
    db.session.commit()
    return {
        "message": "Objednávka bola upravená"
    }

# Zmaž objednávku (DELETE /orders/<id>)
@app.route("/orders/<int:order_id>", methods=['DELETE'])
def delete_order(order_id):
    delete_order = Order.query.get(order_id)
    db.session.delete(delete_order)
    db.session.commit()
    return {
        "message": "Objednávka bola vymazaná"
    }

if __name__ == "__main__":
    app.run()