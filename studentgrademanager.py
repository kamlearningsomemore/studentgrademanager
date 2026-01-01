import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


patch = 'type \'quit\' to quit! Also, new options available'



data = {
    'alice': [47,83,95],
    'timothy': [98,56,100],
    'bob': [67,67,67]
}

assignmentdata = {
    'assignments': ['test1','test2','test3']
}

alldata = assignmentdata | data
df = pd.DataFrame(alldata)
trow = df.index.size


def opening():
    global patch
    print('WELCOME TO STUDENT GRADE MANAGER V1.0')
    print(f'Patch Notes: {patch}')
    choice = input('What would you like to do today? \n1. View All Grades \n2. Change/add a grade \n3. Remove a grade \n4. Show Trends \n5. Add Assignment \n6. Calculate average \n7. See high/low grade report\n8. add student *new* \n*SELECT BY NUMBER*\n')
    if choice.lower().strip() == 'quit':
        print('goodbye!')
        quit()
    elif int(choice) == 1:
        viewgrades()
    elif int(choice) == 2:
        changegrade(input('what action would you like to do? \n1. change grade for one student \n2. change grade for all \n3. change grade for multiple\n'))
    elif int(choice) == 3:
        removegrade(input('what action would you like to do? \n1. remove grade for one student \n2. remove grade for all \n3. remove grade for multiple\n'))
    elif int(choice) == 4:
        showtrends(input(f'{df.info()} \nenter student name\n'))
    elif int(choice) == 5:
        addassignment(input('enter new assignment name\n'))
    elif int(choice) == 6:
        calculateaverage(input(f'{df.info()} \n enter student name\n'))
    elif int(choice) == 7:
        highlow(input(f'{df.info()} enter student name\n'))
    elif int(choice) == 8:
        addstudent(input('enter student name\n'))
    else:
        print('err: choice unclear')
        opening()


def adduser(list):
    newperson = input(f'{df.info()}\n select student (type name)\n')
    list.append(newperson)
    iterate = input('add one more? \n')
    adduser(list) if iterate == 'yes' else print(f'{list} \naction executed')
        

def aconverter(list):
    i=0
    while i < df.index.size:
        list.append(df.loc[i, 'assignments'])
        i+=1



def showtrends(studentname):
    aplot = []
    bplot = []
    i = 0
    while i < df.index.size:
        aplot.append(df.loc[i, 'assignments'])
        bplot.append(df.loc[i, studentname])
        i+=1
    plt.plot(np.array(aplot),np.array(bplot))
    plt.xlabel('assignment')
    plt.ylabel('score')
    plt.title(f'grade trends for {studentname}')
    plt.show()
    opening()

def addassignment(assignmentname):
    global trow
    df.loc[trow+1,'assignments'] = assignmentname
    trow=df.index.size
    choice = input('would you like to enter grades for this assignment? \n')
    changegrade('what action would you like to do? \n1. change grade for one student \n2. change grade for all \n3. change grade for multiple\n') if choice == 'yes' else opening()
    
def addstudent(studentname):
    df[studentname] = np.nan
    userchoice = input('would you like to enter grades for this student? \n')
    changegrade(input('what action would you like to do? \n1. change grade for one student \n2. change grade for all \n3. change grade for multiple\n')) if userchoice == 'yes' else print('action executed'), opening()

def changegrade(userchoice):
    row = 0
    alist = []
    userlist = []
    aconverter(alist)
    print(alist)
    if int(userchoice) == 1:
        selectedperson = input(f'{df.info()}\n select student (type name)\n')
        selectedassignment = input(f'{df['assignments']} select assignment (type name)\n')
        gradechange = input('enter new grade:\n')
        if selectedassignment in alist and selectedperson.strip() in df:
            row = df.index[df['assignments'] == selectedassignment]
            df.loc[row, selectedperson] = float(gradechange)
            print('action executed')
        else:
            print('err: one or more choices not found')
        opening()
    elif int(userchoice) == 2:
        selectedassignment = input(f'{df['assignments']} select assignment (type name)\n')
        gradechange = input('enter new grade:\n')
        if selectedassignment in alist:
            row = df.index[df['assignments'] == selectedassignment]
            for column in df:
                if column != 'assignments':
                    df.loc[row, column] = float(gradechange)
                elif column == 'assignments':
                    continue
        else: 
            print('err: assignment not found')
        opening()
        print('action executed')
    elif int(userchoice) == 3:
        adduser(userlist)
        selectedassignment = input(f'{df['assignments']} select assignment (type name)\n')
        gradechange = input('enter new grade:\n')
        for student in userlist:
            if selectedassignment in alist and student in df:
                row = df.index[df['assignments'] == selectedassignment]
                df.loc[row, student] = float(gradechange)
                print('action executed')
            else:
                print('err: one or more choices not valid')
        opening()
    else:
        print('response not valid; sent to menu')
        opening()


def removegrade(userchoice):
    row = 0
    alist = []
    userlist = []
    if int(userchoice) == 1:
        selectedperson = input(f'{df.info()}\n select student (type name)\n')
        selectedassignment = input(f'{df['assignments']} select assignment (type name)\n')
        aconverter(alist)
        if selectedassignment in alist and selectedperson.strip() in df:
            row = df.index[df['assignments'] == selectedassignment]
            df.loc[row, selectedperson] = np.nan
            print('action executed')
        else:
            print('err: one or more choices not found')
        opening()
    elif int(userchoice) == 2:
        selectedassignment = input(f'{df['assignments']} select assignment (type name)\n')
        if selectedassignment in alist:
            row = df.index[df['assignments'] == selectedassignment]
            for column in df:
                if column != 'assignments':
                    df.loc[row, column] = np.nan
                elif column == 'assignments':
                    continue
        else: 
            print('err: assignment not found')
        print('action executed')
        opening()
    elif int(userchoice) == 3:
        adduser(userlist)
        aconverter(alist)
        selectedassignment = input(f'{df['assignments']} select assignment (type name)\n')
        for student in userlist:
            if selectedassignment in alist and userlist in df:
                row = df.index[df['assignments'] == selectedassignment]
                df.loc[row, student] = np.nan
                print('action executed')
            else:
                print('err: one or more choices not valid')
        opening()
    else:
        print('response not valid; sent to menu')
        opening()

def viewgrades():
    print(df)
    print('action executed')
    opening()

def calculateaverage(student):
    i = 0
    total = 0
    average = 0
    while i < df.index.size:
        if df.loc[i, student] == None:
            continue
        else:
            total += df.loc[i, student]
            i+= 1
    average = total / df.index.size
    print(f'{student}\'s average grade: {average}')
    opening()

def highlow(student): # just change this to df[student].max()/min() 🫩
    i = 0
    itwo = 0
    high = df.loc[0, student.strip()]
    low = df.loc[0,student.strip()]

    while i < df.index.size-1:
        if high == np.nan:
            high = 0
            high = df.loc[i+1,student.strip()] if df.loc[i+1,student.strip()] >= high else high
            i+=1
        else:
            high = df.loc[i+1,student.strip()] if df.loc[i+1,student.strip()] >= high else high
            i+=1
    while itwo <df.index.size-1:
        if low == np.nan:
            low = 100
            low = df.loc[itwo+1,student.strip()] if df.loc[itwo+1,student.strip()] <= low else low
            itwo+=1
        else:
            low = df.loc[itwo+1,student.strip()] if df.loc[itwo+1,student.strip()] <= low else low
            itwo+=1
    print(f'{student}\'s high: {high} / low: {low}')
    opening()

opening()



# print(f'alice\'s high: {high} / low: {low}')



#i = 1
#itwo= 1
#high = 0
#low = 0
#while i < df.index.size-1:
#    if i+1 > df.index.size-1:
#        break
#    else:
#        if df.loc[i, 'alice'] > df.loc[i+1, 'alice']:
#           high = df.loc[i, 'alice']
#            i+=1
#        else:
#            high = df.loc[i+1, 'alice']
#            i+=1
#while itwo <= df.index.size-1:
#    if itwo+1 > df.index.size-1:
#        break
#    else:
#        if df.loc[itwo, 'alice'] < df.loc[itwo+1, 'alice']:
#            low = df.loc[itwo, 'alice']
#           i+=1
#       else:
#            low = df.loc[itwo+1,'alice']
#            itwo+=1
#print(f'alice\'s high: {high} / low: {low}')








# df.loc[3, 'scores'] = int(user_input.strip())
# df['student_names'] = df['student_names'].fillna('none')





#chosenname = input('select name:')
#updatename = input('update name:')

#if chosenname in df:
#  row = df.index(chosenname)
#   df.loc[row, 'student_names'] = updatename
#else:
#    print('try again later')

#print(df)