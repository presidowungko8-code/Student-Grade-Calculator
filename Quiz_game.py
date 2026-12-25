def ask_question(question , answer) :
    user_answer = input(question)
    if user_answer.strip().lower() == answer.lower() :
        print("Correct!")
        return True
    else :
        print("Wrong!")
        return False

#Main Program
name = input("Enter Player Name: ")
print("\n=============================")
print("WELCOME TO THE QUIZ GAME", name)
print("===============================")
score = 0
if ask_question("\nQuestion 1: What is the SI unit of force? :" , "Newton") :
    score = score + 1
if ask_question('Question 2: What is the chemical formula for gold? :' , "Au" ) :
    score += 1
if ask_question('Question 3. Which organ pumps blood around the body? :' , "Heart") :
    score += 1
if ask_question("Question 4. What is the name of the longest side of a right-angled triangle? :" , "Hypotenuse") :
    score += 1
if ask_question("Question 5. What do we call a word that means the opposite of another word? :" , "Antonym") :
    score += 1
if ask_question("Question 6. Who was Liberia's first president? :", "Joseph Jenkins Roberts") :
    score += 1
if ask_question("Question 7. What is the capital city of Liberia? :" , "Monrovia") :
    score += 1
if ask_question("Question 8. What does GDP stand for? :" , "Gross Domestic Product") :
    score += 1
if ask_question("Question 9. How many branches do the liberia government have? : " , "Three" ) :
    score += 1
if ask_question("Question 10. What Does CPU stand for? :" , "Central Processing Unit") :
    score += 1
print("\n===================================================================")
print("\nYour Final Score :", score,"/10")
percentage = (score/10)*100
print("Percentage: " , percentage , "%")
