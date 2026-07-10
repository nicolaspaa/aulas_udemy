'''
teste1 = "a"
teste2 = "asdasddas"
teste3 = 2.3

texto = ("primeiro: {0} " "segundo {1}" " terceiro {2}").format(teste1, teste2, teste3)
print(texto)    

student_scores = [100, 99, 90, 84, 66, 53, 47]
student_names =  ['Joci', 'Sara','Kora','Jan','John','Bern', 'Fred']
def student_ranking(student_scores, student_names):
    names_scores = []
    for index, value in enumerate(student_scores):
        entry = str((index + 1)) + '.' + student_names[index] + ': ' + str(value)
        names_scores.append(entry)
    return names_scores
print(student_ranking(student_scores, student_names))'''
