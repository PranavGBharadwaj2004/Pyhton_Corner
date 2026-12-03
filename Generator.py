def counter(start,end):
    for i in range(start,end+1):
        yield i

for number in counter(1,5):
    print(number)

#Output
#PS C:\Users\MY.AC.P2MCA25029\.vscode\APP Lab> & "C:\Program Files\Python314\python.exe" "c:/Users/MY.AC.P2MCA25029/.vscode/APP Lab/Generator.py"
#1
#2
#3
#4
#5

#Generators are the tools used to create iterators in a highly-eeffiient manner.