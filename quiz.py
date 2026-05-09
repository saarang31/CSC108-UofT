print("This questionnaire decides what kind of person you are")

print("")

print("Q1) Between which month period were you born in?")
print("A) January to April")
print("B) May to August")
print("C) September to December")

ans_1 = str(input("Type your answer here: "))
while ans_1 not in ("A)","B)","C)"):
    print("Please write A), B) or C)")
    ans_1 = str(input("Type your answer here: "))
    


print("")
print("Q2) Are you a")
print("A) Child")
print("B) Teenager")
print("C) Adult")
ans_2 = str(input("Type your answer here: "))
while ans_2 not in("A)", "B)", "C)"):
    print("Please write A), B) or C)")
    ans_2 = str(input("Type your answer here: "))



print("")
print("Q3) What would you rather have on a rainy day?")
print("A) Hot Chocolate")
print("B) Noodles")
print("C) Soup")
ans_3 = str(input("Type your answer here: "))
while ans_3 not in ("A)", "B)", "C)"):
    print("Please write A), B) or C)")
    ans_3 = str(input("Type your answer here: "))

Score_A = Score_B = Score_C = 0



for ans in (ans_1,ans_2,ans_3):
    if ans=="A)":
        Score_A += 1
    if ans=="B)":
        Score_B += 1
    if ans=="C)":
        Score_C += 1
max_score = max(Score_A, Score_B, Score_C)
if max_score == Score_A:
    print("You are sweet and innocent")
elif max_score == Score_B:
    print("You are awesome and know how to enjoy life!")
elif max_score == Score_C:
    print("You are calm and kind")

        
    



