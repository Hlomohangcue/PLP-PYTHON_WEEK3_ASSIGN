# Python Week 3 Assignment: Discount Calculator

def calculate_discount(price, discount_percent):
    """
    Calculate the final price after applying a discount.
    
    Parameters:
    price (float): The original price of the item
    discount_percent (float): The discount percentage to apply
    
    Returns:
    float: The final price after discount (if applicable) or original price
    """
    # Check if discount is 20% or higher
    if discount_percent >= 20:
        # Calculate discount amount
        discount_amount = price * (discount_percent / 100)
        # Calculate final price after discount
        final_price = price - discount_amount
        return final_price
    else:
        # Return original price if discount is less than 20%
        return price


def main():
    """
    Main function to handle user input and display results.
    """
    print("=" * 50)
    print("        DISCOUNT CALCULATOR")
    print("=" * 50)
    
    try:
        # Get user input for original price
        price = float(input("Enter the original price of the item: $"))
        
        # Validate that price is positive
        if price < 0:
            print("Error: Price cannot be negative!")
            return
        
        # Get user input for discount percentage
        discount_percent = float(input("Enter the discount percentage: "))
        
        # Validate that discount percentage is not negative
        if discount_percent < 0:
            print("Error: Discount percentage cannot be negative!")
            return
        
        # Calculate the final price using our function
        final_price = calculate_discount(price, discount_percent)
        
        # Display results
        print("\n" + "=" * 50)
        print("           CALCULATION RESULTS")
        print("=" * 50)
        print(f"Original Price: ${price:.2f}")
        print(f"Discount Percentage: {discount_percent}%")
        
        # Check if discount was applied and display appropriate message
        if discount_percent >= 20:
            discount_amount = price - final_price
            print(f"Discount Applied: YES")
            print(f"Discount Amount: ${discount_amount:.2f}")
            print(f"Final Price: ${final_price:.2f}")
            print(f"You saved: ${discount_amount:.2f}!")
        else:
            print(f"Discount Applied: NO (minimum 20% required)")
            print(f"Final Price: ${final_price:.2f}")
            print("No discount applied - original price maintained.")
        
        print("=" * 50)
        
    except ValueError:
        print("Error: Please enter valid numbers for price and discount percentage!")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    # Run the main program
    main()
    
    print("\nThank you for using the Discount Calculator!")


# End of the discount calculator program
