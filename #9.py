breed=input('Собака короткошерстной породы? ')
if breed=='да':
    height_1=input('Рост собаки менее 50 см? ')
    if height_1=='да':
        tail=input('У собаки короткий хвост? ')
        if tail=='да':
            print('английский бульдог')
        else:
            ears_1=input('У собаки длинные уши? ')
            if ears_1=='да':
                print('гончая')
            else:
                body=input('У собаки короткое тело? ')
                if body=='да':
                    print('мопс')
                else:
                    print('чихуахуа')
    else:
        weight=input('Собака весит более 50 кг? ')
        if weight=='да':
            print('датский дог')
        else:
            print('фоксхаунд')
else:
    height_2=input('Рост собаки менее 50 см? ')
    if height_2=='да':
        temper=input('У собаки доброжелательный характер? ')
        if temper=='да':
            print('кокер-спаниэль')
        else:
            print('ирландский сеттер')
    else:
        height_3 = input('Рост собаки менее 70 см? ')
        if height_3=='да':
            ears_2=input('У собаки длинные уши? ')
            if ears_2=='да':
                print('большой вандейский грифон')
            else:
                print('колли')
        else:
            color_1=input('Окрас рыжий с белыми отметинами? ')
            if color_1=='да':
                print('сенбернар')
            else:
                color_2=input('Белоснежный окрас? ')
                if color_2=='да':
                    print('ирландский волкодав')
                else:
                    print('ньюфаундленд')