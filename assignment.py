# You can remove 'pass' if you written code in the function
# Every exercise must use exception handling: try / except:


# Given class for Exercise 2 - do not change it
class Question:
    def __init__(self, Text, Answer, Points):
        self.__Text = Text
        self.__Answer = Answer
        self.__Points = Points

    def GetText(self):
        return self.__Text

    def GetAnswer(self):
        return self.__Answer

    def GetPoints(self):
        return self.__Points

def ReadPlayers(FileName):
    try:
        r = []
        file = open(FileName, "r")
        lines = file.readlines()
        name = ""
        score=-1
        for i in lines:
            
            clean = i.strip()
            for c in range(len(clean)):
                if clean[c] == ",":
                    score = int(clean[c + 2:])
                    name = clean[:c]
                    r.append([name, score])
                    break
          
        return r
    except  FileNotFoundError:
        print("File not found")
        return r


# Exercise 2
def ReadQuestions(FileName):
    # Write your code here
    pass


# Exercise 3
def WritePlayers(FileName, Players):
    # Write your code here
    pass


# Exercise 4
def ReadEmployees(FileName):
    # Write your code here
    pass
