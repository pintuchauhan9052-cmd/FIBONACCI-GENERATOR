def generate_fibonacci(n):
    """Generates a Fibonacci sequence up to n terms."""
    if n <= 0:
        return []
    elif n == 1:
        return [0]
    
    # Initialize the sequence with the first two terms
    sequence = [0, 1]
    
    # Generate subsequent terms using a loop
    while len(sequence) < n:
        next_term = sequence[-1] + sequence[-2]
        sequence.append(next_term)
        
    return sequence

def main():
    print("--- Fibonacci Generator ---")
    try:
        # Get user input
        terms = int(input("Enter the number of terms to generate: "))
        
        if terms <= 0:
            print("Please enter a positive integer greater than 0.")
        else:
            result = generate_fibonacci(terms)
            print(f"\nFibonacci sequence ({terms} terms):")
            print(result)
            
    except ValueError:
        print("Invalid input! Please enter a valid integer.")

if _name_ == "_main_":
    main()