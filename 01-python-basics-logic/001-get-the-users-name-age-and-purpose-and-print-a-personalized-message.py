# Problem 1
# Get the user's name, age, and purpose and print a personalized message.
#
# Your process:
# 1. Understand the problem
# 2. Write the algorithm in plain language
# 3. Implement it yourself
# 4. Test normal cases
# 5. Test edge cases
# 6. Debug
#
# TODO: Write your solution below.

def main():
    name=input("What is your name ?")
    age=int(input("How old are you?"))
    purpose=input("What is your purpose?")
    if 13<age<=18 :
        print(f"Nice {name}! At age {age} years old, having {purpose} as your purpose is awesome! ")
    elif 18<age<26 :
        print(f"Hey {name}! You are {age} - Do your best for '{purpose}'!")
    else :
        print(f"keep going on {name}! At age {age}, its always the right time for '{purpose}'! ")


if __name__ == "__main__":
    main()
