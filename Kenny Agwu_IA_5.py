# Kenny Agwu_IA_5
# This program calculates the average of three test scores
# and displays a message based on the student's performance.

# Define a function to get the average of three scores
def get_average():
    # Ask the user to enter three test scores
    test1 = float(input("Enter score for test 1: "))
    test2 = float(input("Enter score for test 2: "))
    test3 = float(input("Enter score for test 3: "))

    # Calculate the average
    average = (test1 + test2 + test3) / 3

    # Return the average value
    return average


# Define a function to check and display a message based on the average
def check_average(avg):
    # Use if/elif/else statements to determine message
    if avg > 95:
        print(f"Congratulations! You did great! Your average is {avg:.2f}.")
    elif avg >= 85 and avg <= 95:
        print(f"You did great, but did not reach the Top High. Your average is {avg:.2f}.")
    elif avg >= 70 and avg <= 84:
        print(f"Good effort, but you could do better. Your average is {avg:.2f}.")
    else:
        print(f"You need to study harder next time. Your average is {avg:.2f}.")


# Define the main function that starts the program
def main():
    # Call get_average to get the average score
    avg = get_average()

    # Call check_average to analyze and display result
    check_average(avg)


# Call main() to start the program
main()
