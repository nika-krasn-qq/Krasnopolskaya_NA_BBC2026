while True:
    choice = input('Введите номер уровня (1-5) или "ExIt" для выхода: ')

    if choice == 'ExIt':
        print('Программа завершена!')
        break

    # Уровень 1
    if choice == '1':
        print('Уровень 1: upper, lower, capitalize')
        print('upper - верхний регистр, lower - нижний регистр, capitalize - первая буква заглавная')

        text_1 = 'пРиВет - МИР'
        print('Пример:', text_1)
        print('upper:', text_1.upper())
        print('lower:', text_1.lower())
        print('capitalize:', text_1.capitalize())

        choice_method = input('Введите метод: ')
        if choice_method == 'ExIt':
            break

        word = input('Введите текст: ')
        if choice_method == 'upper':
            print(word.upper())
        elif choice_method == 'lower':
            print(word.lower())
        elif choice_method == 'capitalize':
            print(word.capitalize())
        else:
            print('Такого метода нет.')

    # Уровень 2
    elif choice == '2':
        print('Уровень 2: find, replace, count, index')
        print('find - индекс подстроки (или -1), index - индекс (или ошибка), replace - замена, count - подсчёт')

        text_2 = 'Ботать-это_круто.Очень_круто'
        print('Пример:', text_2)
        print('find("круто"):', text_2.find('круто'))
        print('replace("круто", "мощно"):', text_2.replace('круто', 'мощно'))
        print('count("о"):', text_2.count('о'))
        print('index("круто"):', text_2.index('круто'))

        choice_method = input('Введите метод: ')
        if choice_method == 'ExIt':
            break

        word = input('Введите строку: ')
        if choice_method == 'find':
            sub_word = input('Введите подстроку: ')
            print(word.find(sub_word))
        elif choice_method == 'replace':
            sub_word = input('Что заменить: ')
            new_sub_word = input('На что заменить: ')
            print(word.replace(sub_word, new_sub_word))
        elif choice_method == 'count':
            sub_word = input('Введите подстроку: ')
            print(word.count(sub_word))
        elif choice_method == 'index':
            sub_word = input('Введите подстроку: ')
            if sub_word in word:
                print(word.index(sub_word))
            else:
                print('Подстрока не найдена.')
        else:
            print('Такого метода нет.')

    # Уровень 3
    elif choice == '3':
        print('Уровень 3: split, join')
        print('split - делит строку на список по разделителю, join - соединяет слова через разделитель')

        text_3 = '1,2,3,4'
        print('Пример:', text_3)
        print('split(","):', text_3.split(','))
        print('"-".join():', '-'.join(text_3.split(',')))

        choice_method = input('Введите метод: ')
        if choice_method == 'ExIt':
            break

        if choice_method == 'split':
            word = input('Введите строку: ')
            sub_word = input('Введите разделитель: ')
            print(word.split(sub_word))
        elif choice_method == 'join':
            words = input('Введите слова через пробел: ').split()
            sub_word = input('Введите разделитель: ')
            print(sub_word.join(words))
        else:
            print('Такого метода нет.')

    # Уровень 4
    elif choice == '4':
        print('Уровень 4: isdigit, isalpha, strip, format, r, f')
        print('isdigit - только цифры, isalpha - только буквы, strip - убирает края')
        print('format и f - подстановка значений в строку, r - сырая строка (игнорирует \\n и \\t)')

        text_4 = '1234*&%^$'
        text_4_2 = '___abc1234__'
        print('Примеры:', text_4, 'и', text_4_2)
        print('isdigit:', text_4.isdigit())
        print('isalpha:', text_4.isalpha())
        print('strip("_"):', text_4_2.strip('_'))
        print('format:', 'Строка: {}'.format(text_4))
        print(f'f-строка: Очищенная строка = {text_4_2.strip("_")}')
        print(r'r-строка: C:\new\test.py')

        choice_method = input('Введите метод: ')
        if choice_method == 'ExIt':
            break

        word = input('Введите слово или число: ')
        if choice_method == 'isdigit':
            print(word.isdigit())
        elif choice_method == 'isalpha':
            print(word.isalpha())
        elif choice_method == 'strip':
            chars = input('Какие символы убрать по краям (Enter — убрать пробелы): ')
            print(word.strip(chars) if chars else word.strip())
        elif choice_method == 'format':
            print('Ваш текст: {}'.format(word))
        elif choice_method == 'f':
            print(f'Ваш текст: {word}')
        elif choice_method == 'r':
            print(r'Raw-строка не обрабатывает \n и \t, ваш текст:', word)
        else:
            print('Такого метода нет.')

    # Уровень 5
    elif choice == '5':
        print('Уровень 5: очистка строки (strip, replace, capitalize)')

        text_5 = '----pY+Hon;is;AWESome----'
        print('Исходная строка:', text_5)
        clean_text = text_5.strip('-. ').replace('+', 't').replace(';', ' ').capitalize()
        print('Результат:', clean_text)

        user_text = input('Введите свою строку: ')
        clean_user = user_text.strip('-. ').replace('+', 't').replace(';', ' ').capitalize()
        print('Результат:', clean_user)

    else:
        print('Неверный номер уровня. Выберите от 1 до 5.')
