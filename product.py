import sys

def check_stock_status(quantity):
    if quantity > 20:
        return "In Stock"
    elif quantity > 0:
        return "Limited Stock"
    else:
        return "Out of Stock"

if __name__ == "__main__":

    script_name = sys.argv[0]

    # If user provides input from command line
    if len(sys.argv) == 4:
        product_name = sys.argv[1]
        product_category = sys.argv[2]
        quantity = int(sys.argv[3])
        print("User provided product details:")
    else:
        # Default values
        product_name = "Wireless Mouse"
        product_category = "Electronics"
        quantity = 15
        print("No input given - using default values:")

    status = check_stock_status(quantity)

    print("\n========== Product Stock Details ==========")
    print("Script Name:", script_name)
    print("Product Name:", product_name)
    print("Category:", product_category)
    print("Available Quantity:", quantity)
    print("Stock Status:", status)