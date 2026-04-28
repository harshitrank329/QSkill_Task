import numpy as np

def get_matrix(name):
    print(f"\n--- Input Matrix {name} ---")
    rows = int(input(f"Enter rows for {name}: "))
    cols = int(input(f"Enter columns for {name}: "))
    
    print(f"Enter the elements row by row (space-separated):")
    elements = []
    for i in range(rows):
        row = list(map(float, input(f"Row {i+1}: ").split()))
        elements.append(row)
    return np.array(elements)

def display_menu():
    print("\n" + "="*25)
    print(" MATRIX OPERATIONS TOOL")
    print("="*25)
    print("1. Addition (A + B)")
    print("2. Subtraction (A - B)")
    print("3. Multiplication (A * B)")
    print("4. Transpose (A^T)")
    print("5. Determinant (det(A))")
    print("6. Exit")
    return input("Select an operation (1-6): ")

def main():
    # Start with at least one matrix
    mat_a = get_matrix("A")
    
    while True:
        choice = display_menu()
        
        try:
            if choice == '1':
                mat_b = get_matrix("B")
                print("\nResult (A + B):\n", mat_a + mat_b)
            
            elif choice == '2':
                mat_b = get_matrix("B")
                print("\nResult (A - B):\n", mat_a - mat_b)
                
            elif choice == '3':
                mat_b = get_matrix("B")
                # Using @ or .dot() for matrix multiplication, not *
                print("\nResult (A @ B):\n", mat_a @ mat_b)
                
            elif choice == '4':
                print("\nTranspose of A:\n", mat_a.T)
                
            elif choice == '5':
                if mat_a.shape[0] == mat_a.shape[1]:
                    det = np.linalg.det(mat_a)
                    print(f"\nDeterminant of A: {det:.2f}")
                else:
                    print("\nError: Determinant requires a square matrix!")
            
            elif choice == '6':
                print("Logging off. Good luck with your studies!")
                break
            else:
                print("Invalid choice, try again.")
                
        except Exception as e:
            print(f"\nMath Error: {e}")
            print("Make sure dimensions are compatible!")

if __name__ == "__main__":
    main()