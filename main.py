# Представьте, что у вас есть таблица из 10 учеников с оценками учеников по 5 разным предметам. Вам нужно выполнить несколько шагов, чтобы проанализировать эти данные:

# 1. Самостоятельно создайте DataFrame с данными
# 2. Выведите первые несколько строк DataFrame, чтобы убедиться, что данные загружены правильно
# 3. Вычислите среднюю оценку по каждому предмету
# 4. Вычислите медианную оценку по каждому предмету
# 5. Вычислите Q1 и Q3 для оценок по математике:
# Q1_math = df['Математика'].quantile(0.25)
# Q3_math = df['Математика'].quantile(0.75)
# 6. можно также попробовать рассчитать IQR
# 7. Вычислите стандартное отклонение

import pandas as pd
from faker import Faker
import random

fake = Faker('ru_RU')

def get_gendered_last_name(first_name):
    male_exceptions = ['Никита', 'Данила', 'Добрыня', 'Кузьма', 'Лука', 'Фома', 'Илья', 'Игорь']
    if first_name[-1] in 'бвгджзйклмнпрстфхцчшщ':
        return fake.last_name_male()
    else:
        return fake.last_name_female()

names = []

for _ in range(10):
    first_name = fake.first_name()
    last_name = get_gendered_last_name(first_name)
    names.append(f"{last_name} {first_name}")

print(names)

maths = [random.randint(2, 5) for _ in range(10)]
rus = [random.randint(2, 5) for _ in range(10)]
lit = [random.randint(2, 5) for _ in range(10)]
phys = [random.randint(2, 5) for _ in range(10)]
chem = [random.randint(2, 5) for _ in range(10)]

data = {
    'Имя': names,
    'Математика': maths,
    'Русский язык': rus,
    'Литература': lit,
    'Физика': phys,
    'Химия': chem
}

df = pd.DataFrame(data)

print(df.head())

print(f"Математика: средний балл - {df['Математика'].mean()}")
print(f"Русский язык: средний балл - {df['Русский язык'].mean()}")
print(f"Литература: средний балл - {df['Литература'].mean()}")
print(f"Физика: средний балл - {df['Физика'].mean()}")
print(f"Химия: средний балл - {df['Химия'].mean()}")

print(f"Математика: медианный балл - {df['Математика'].median()}")
print(f"Русский язык: медианный балл - {df['Русский язык'].median()}")
print(f"Литература: медианный балл - {df['Литература'].median()}")
print(f"Физика: медианный балл - {df['Физика'].median()}")
print(f"Химия: медианный балл - {df['Химия'].median()}")

Q1 = df['Математика'].quantile(0.25)
Q3 = df['Математика'].quantile(0.75)
print(f"Математика: Q1 - {Q1}")
print(f"Математика: Q3 - {Q3}")

IQR = Q3 - Q1
print(f"Математика: IQR - {IQR}")


print(f"Математика: стандартное отклонение - {df['Математика'].std()}")