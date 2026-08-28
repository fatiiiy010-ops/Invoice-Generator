customer_name = input('Enter customer name : ')
products = []
def add_product():
    product_name = input('Enter your product name : ')
    product_price = float(input('Enter the product price : '))
    quantity = int(input('Enter the product quantity : '))
    products.append([product_name, product_price, quantity])
def display_invoice():
    total_amount = 0

    print('\n=====> INVOICE <=====\n')
    print(f'Customer Name : {customer_name}')
    for product_name, product_price, quantity in products :
        subtotal = product_price * quantity
        total_amount += subtotal
        print(f'Product Name : {product_name}')
        print(f'Product Price : {product_price}')
        print(f'Quantity : {quantity}')
        print(f'Subtotal : {subtotal}\n')
    print(f'Total Amount  {total_amount}')
while True:
    add_product()
    more = input('Do you want to add another product? (yes/no): ')
    if more == 'no':
        break
display_invoice()