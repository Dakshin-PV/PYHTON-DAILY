def palindrome(num):
    original = str(num)
    reversed = original[::-1]
    if original==reversed:
        print("The given number is palindrome")
    else:
        print("Not")
palindrome(121)
palindrome(123)
palindrome(223422)
