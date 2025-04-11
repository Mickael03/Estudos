def count_words(path, filename):
    try:
        with open(path + filename, encoding='utf-8') as f_obj:
            contents = f_obj.read()
    except FileNotFoundError:
        msg = 'Soory, the file ' + filename[:-4] + ' does not exist.'
        print(msg)
        pass
    else:
        words = contents.split()
        num_words = len(words)
        print('The file ' + filename[:-4] + ' has about ' + str(num_words) + ' words.')

path = 'c:/Users/Mickael/OneDrive/Projects/Curso Intensivo de Python/python_work/capitulo_10/Arquivos_txt/'
filename = 'Alice in Wonderland.txt'

count_words(path, filename)

filenames = ['Alice in Wonderland.txt', 'Siddhartha.txt', 'Moby Dick.txt', 'Little Women.txt']
for filename in filenames:
    count_words(path, filename)