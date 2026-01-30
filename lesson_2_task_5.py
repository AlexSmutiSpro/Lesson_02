m = int(input('Месяц : '))


def month_to_season(m):
    if 1 <= m <= 2 or m == 12:
        return ('Зима')
    elif 3 <= m <= 5:
        return ('Весна')
    elif 6 <= m <= 8:
        return ('Лето')
    elif 9 <= m <= 11:
        return ('Осень')
    else:
        return ('Нет такого')


print((month_to_season)(m))
