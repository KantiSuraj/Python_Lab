# dict1 = {"Physics":[90,98,91],"Chemistry":[85,1,79],"Maths":[75,80,75],"PE":[91,90,89],"English":[65,70,65]}
# subj = ["Physics","Chemistry","Maths","PE","English"]


def min_dict(subj,marks):
    n = len(subj)
    mindict = {}
    for i in range(0 , n):
        mini = 100
        temp = marks[i]
        for j in range(0,len(temp)):
            if temp[j] < mini:
                mini = temp[j]
        mindict[subj[i]] = mini
    print(mindict)
    return mindict

def main(subj,marks):
    n = len(subj)
    mindict = min_dict(subj,marks)
    subject = 0
    mini = 100
    for i in range(0 , n):
        if mindict[subj[i]] < mini:
            mini = mindict[subj[i]]
            subject = subj[i]
    print(subject ,mindict[subject])

def user_input():
    marks = []
    subj = []
    n = int(input("Enter the number of subj\n"))
    i=0
    while i < n:
        name_subj = input("Enter the name of the subject\n")
        subj.append(name_subj)
        m = int(input("Enter the number of exm\n"))
        temp = []
        j = 0
        while j < m:
            score = int(input("Enter the score\n"))
            temp.append(score)
            j += 1
        marks.append(temp)
        i +=1
    main(subj , marks)

user_input()
        



        

