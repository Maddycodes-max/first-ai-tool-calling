def get_product_price(product_name: str):
    """Find the price of a product."""

    products = {
        "laptop": 45000,
        "phone": 20000,
        "headphones": 2500
    }

    product_name = product_name.lower()

    if product_name in products:
        return products[product_name]

    return "Product not found"