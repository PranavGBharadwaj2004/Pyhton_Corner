#Give a sentence,count how may times each word occurs

from collections import Counter

sentence="Python data science python machiene learning data python"
words=sentence.split()
frequrncy=Counter(words)

print("Freq of words",frequrncy)
print("Display the most common words:", frequrncy.most_common(3))

#O/P
#for most_common(2)
#PS C:\Users\MY.AC.P2MCA25029\.vscode\APP Lab> & "C:\Program Files\Python314\python.exe" "c:/Users/MY.AC.P2MCA25029/.vscode/APP Lab/Give a sentence,count how may times each word occurs.py"00)
#Freq of words Counter({'data': 2, 'python': 2, 'Python': 1, 'science': 1, 'machiene': 1, 'learning': 1})
#Display the most common words: [('data', 2), ('python', 2)]

#for most_common(3)
#PS C:\Users\MY.AC.P2MCA25029\.vscodab> & "C:\Program Files\Python314\python.exe" "c:/Users/MY.AC.P2MCA25029/.vscode/APP Lab/Give a sentence,count how may times each word occurs.py"
#Freq of words Counter({'data': 2, 'python': 2, 'Python': 1, 'science': 1, 'machiene': 1, 'learning': 1})
#Display the most common words: [('data', 2), ('python', 2), ('Python', 1)]