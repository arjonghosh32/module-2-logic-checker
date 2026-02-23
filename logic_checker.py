# -------------------------------------------------📌 Step 2: Welcome Message---------------------------------

print("Welcome to Smart Eligibility & Performance Checker\n")


# -------------------------------------------------📌 Step 3: User Input Section-------------------------------


name = input("Enter your name :")
Age = float(input("Enter your age :"))
score = float(input("Enter your exam score (0-100) :"))
Monthly_income = float(input("Enter your monthly income :"))

print()
# --------------------------------------------------📌 Step 4: Age Eligibility Check----------------------------

if Age < 18:
    print("You are not eligible due to age restriction.")
else:
    print("Age requirement passed.")    


# ---------------------------------------------------📌 Step 5: Score Evaluation (Using elif)---------------------

if score >= 90:
    grade = "A"
elif score >= 75:
    grade = "B"
elif score >= 60:
    grade = "C"
else:
    grade = "Fail"

print("Grade",grade)



# --------------------------------------------------📌 Step 6: Financial Support Check---------------------------

if Monthly_income < 20000 and score > 75:
    scholarship = "Eligible"
    print("Eligible for scholarship support.")
else:
    scholarship = "not Eligible"
    print("Not eligible for scholarship support.") 

# -------------------------------------------------📌 Step 7: Nested Condition (Advanced)------------------------

if Age >= 18:
    if score >= 60:
      print("You passed the program.")
    else:
        print("You failed the program.")
else:
    print("Program access denied.")            

print()


# --------------------------------------------------📌 Step 8: Final Summary Output----------------------------

print("Name :",name)
print("Age :",Age)
print("Score :",score)
print("Grade :",grade)
print("Scholarship :",scholarship)

print()
# -----------------------------------------------------📌 Step 9: Debugging Task--------------------------------
# if Age >= 18
#     if grade >= "C"
#     print("You passed")
#     else:
#         print("You are failed")    

# --------------After solved---->


if Age >= 18:
    if grade >= "C":
        print("You passed")
    else:
        print("You are failed")    
    
     
