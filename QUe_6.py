# The parameter weekday is True if it is a weekday, and the parameter vacation is True if we are on vacation. We sleep in if it is not a weekday or we're on vacation. Return True if we sleep in.

weekday_input = input("Is it a weekday? (yes/no): ").strip().lower()
vacation_input = input("Are we on vacation? (yes/no): ").strip().lower()

weekday = True if weekday_input == "yes" else False
vacation = True if vacation_input == "yes" else False

def sleep_in(weekday, vacation):
    return not weekday or vacation


print("Can we sleep in?", sleep_in(weekday, vacation))