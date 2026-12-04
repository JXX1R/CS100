def selectDifficulty():
    #this function asks the user to select easy or hard difficulty
    difficulty=input("Choose a difficulty level (easy/very hard): " )
    return difficulty
def calculateScore(answerCorrect):
    #this function counts how many times a correct answer was chosen
    totalCorrect=0
    for i in answerCorrect:
        totalCorrect+=i
    return totalCorrect
def displayResults(totalCorrect):
    #this function prints the closing remarks to the user
    print("\nCongratulations, the game is over...you got " + str(totalCorrect) + "/15 correct!!!")
    print("\nGoodbye")
def triviaRun():
    #this function is the main logic of the game, it contains the important answer/question lists and corresponds correct answer choices to the key
    #ai was only used to create questions and answers/keys, and then format them into lists
    # -> in order to save time from copying and pasting a dozen lines
    print("Welcome to the trivia game")
    startVal=input("Do you want to start the game? (yes/no): ")
    easyQuestionList=["What is the largest planet in our solar system?",
    "Who developed the theory of general relativity?",
    "What is the capital of Japan?",
    "Which programming language is primarily used for web page structure?",
    "How many bones are in the average adult human body?",
    "Which country invented pizza as we know it today?",
    "What is the chemical symbol for gold?",
    "In what year did the first iPhone launch?",
    "Which ocean is the largest on Earth?",
    "What does CPU stand for?",
    "Who wrote the famous play Romeo and Juliet?",
    "What is the square root of 144?",
    "Which animal is known as the fastest land animal?",
    "What is the main gas found in Earth's atmosphere?",
    "Which company created the Windows operating system?"]
    hardQuestionList=[
    "What is the only element whose name comes from a planet?",
    "What is the approximate value of the Euler-Mascheroni constant?",
    "Which mathematician proved the incompleteness theorems?",
    "What is the deepest known point in Earth's oceans?",
    "Which civilization developed the first known writing system?",
    "What is the smallest prime number greater than 100?",
    "Which moon in our solar system has a dense atmosphere primarily composed of nitrogen?",
    "What is the name of the boundary surrounding a black hole beyond which nothing can escape?",
    "Who was the first woman to win a Nobel Prize?",
    "What is the most abundant metal in Earth's crust?",
    "Which programming language was originally called Oak?",
    "What is the SI unit of electrical capacitance?",
    "Which scientist formulated the uncertainty principle?",
    "What is the largest known volcano in the solar system?",
    "Which ancient Greek mathematician is known for the method of exhaustion?"]
    easyAnswerChoices=[
    ["A. Earth", "B. Saturn", "C. Jupiter", "D. Neptune"],
    ["A. Isaac Newton", "B. Albert Einstein", "C. Galileo Galilei", "D. Nikola Tesla"],
    ["A. Seoul", "B. Beijing", "C. Bangkok", "D. Tokyo"],
    ["A. Python", "B. HTML", "C. Java", "D. C++"],
    ["A. 206", "B. 212", "C. 198", "D. 220"],
    ["A. France", "B. Greece", "C. Italy", "D. Spain"],
    ["A. Go", "B. Gd", "C. Ag", "D. Au"],
    ["A. 2005", "B. 2007", "C. 2009", "D. 2010"],
    ["A. Atlantic Ocean", "B. Indian Ocean", "C. Pacific Ocean", "D. Arctic Ocean"],
    ["A. Central Processing Unit", "B. Computer Personal Utility", "C. Central Program Utility", "D. Core Processing User"],
    ["A. Charles Dickens", "B. William Shakespeare", "C. Mark Twain", "D. Jane Austen"],
    ["A. 10", "B. 11", "C. 12", "D. 14"],
    ["A. Lion", "B. Horse", "C. Cheetah", "D. Leopard"],
    ["A. Oxygen", "B. Carbon dioxide", "C. Hydrogen", "D. Nitrogen"],
    ["A. Apple", "B. Google", "C. Microsoft", "D. IBM"]]
    hardAnswerChoices=[
    ["A. Mercury", "B. Uranium", "C. Helium", "D. Selenium"],
    ["A. 0.5772", "B. 1.6180", "C. 2.7182", "D. 3.1415"],
    ["A. Alan Turing", "B. Kurt Gödel", "C. Bertrand Russell", "D. David Hilbert"],
    ["A. Tonga Trench", "B. Java Trench", "C. Mariana Trench", "D. Puerto Rico Trench"],
    ["A. Egyptians", "B. Sumerians", "C. Romans", "D. Phoenicians"],
    ["A. 103", "B. 107", "C. 109", "D. 111"],
    ["A. Europa", "B. Titan", "C. Ganymede", "D. Triton"],
    ["A. Event Horizon", "B. Photon Sphere", "C. Singularity", "D. Accretion Disk"],
    ["A. Marie Curie", "B. Rosalind Franklin", "C. Ada Lovelace", "D. Lise Meitner"],
    ["A. Iron", "B. Copper", "C. Aluminum", "D. Zinc"],
    ["A. Python", "B. Java", "C. C#", "D. JavaScript"],
    ["A. Volt", "B. Farad", "C. Ohm", "D. Tesla"],
    ["A. Niels Bohr", "B. Max Planck", "C. Werner Heisenberg", "D. Erwin Schrödinger"],
    ["A. Olympus Mons", "B. Mauna Kea", "C. Mount Everest", "D. Arsia Mons"],
    ["A. Euclid", "B. Archimedes", "C. Pythagoras", "D. Aristotle"]]
    easyAnswerKey=["C","B","D","B","A","C","D","B","C","A","B","C","C","D","C"]
    hardAnswerKey=["A","A","B","C","B","B","B","A","A","C","B","B","C","A","B"]
    answerCorrect=[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
    if startVal.lower()=="yes":
        diff=selectDifficulty().lower()
        if diff=="easy":
            questionList=easyQuestionList
            answerChoices=easyAnswerChoices
            answerKey=easyAnswerKey
        elif diff=="very hard":
            questionList=hardQuestionList
            answerChoices=hardAnswerChoices
            answerKey=hardAnswerKey
        else:
            print("invalid difficulty")
            return
        print("Starting the game...")
        count=1
        for i in range(15):
            print("Question",count,"...",questionList[i])
            print(answerChoices[i][0] + "\n" + answerChoices[i][1] + "\n" + answerChoices[i][2] + "\n" + answerChoices[i][3])
            if input("Enter your answer as a single capital letter: ")==answerKey[i]:
                answerCorrect[i]=1
            count+=1
            totalCorrect=calculateScore(answerCorrect)
        displayResults(totalCorrect)
    elif startVal=="no":
        print("k man whatever")
    else:
        print("invalid")
triviaRun()
