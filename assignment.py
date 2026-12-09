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
        score = -1
        for i in range(0,len(lines)-1,2):
            name=lines[i].strip()
            score=int(lines[i+1])
            r.append([name,score])
        return r
    except  FileNotFoundError:
        print("File not found")
        return r



# Exercise 2
def ReadQuestions(FileName):
    
    try:
        r = []
        file = open(FileName, "r")
        lines = file.readlines()
        q=""
        a=""
        p=-1
        for i in range(0,len(lines)-1,3):
            q=lines[i].strip()
            a=lines[i+1].strip()
            p=int(lines[i+2].strip())
            r.append(Question(q,a,p))
        return r
    except  FileNotFoundError:
        print("File not found")
        return r



# Exercise 3
# Exercise 3
def WritePlayers(FileName, Players):
    try:
        file = open(FileName, "w")
        for i in range (len(Players)):
            file.write(f"{Players[i][0]}\n{Players[i][1]}\n")
        file.close()
        return True
    except IOError:
        print("Cannot save")
        return False


# Exercise 4
def ReadEmployees(FileName):
    Data = []

    try:
        File = open(FileName, "r")
        EmpID = File.readline().strip()
        while EmpID != "":
            Pay = float(File.readline().strip())
            Temp = File.readline().strip()
            try:
                Bonus = float(Temp)
                Title = File.readline().strip()
            except ValueError:
                Bonus = 0
                Title = Temp

            Data.append([EmpID, Pay, Title, Bonus])
            EmpID = File.readline().strip()

        File.close()
        return Data

    except FileNotFoundError:
        print("File not found")
        return Data

