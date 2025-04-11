path = 'c:/Users/Mickael/OneDrive/Projects/Curso Intensivo de Python/python_work/capitulo_10/Arquivos_txt/'

filename = 'Alice in Wonderland.txt'

try:
    with open(path + filename, encoding='utf-8') as f_obj:
        contents = f_obj.read()
except FileNotFoundError:
    msg = 'Sorry, the file ' + filename[:-4] + ' does not exist.'
    print(msg)
else:
    title = 'Alice in Wonderland'
    print(title)
    print(title.split())
    print('\n\n')

    words = contents.split()
    num_words = len(words)
    print('The file ' + filename + ' has about ' + str(num_words) + ' words.' )
