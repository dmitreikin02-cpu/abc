import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random

np.random.seed(42)
random.seed(42)


def create_test_stock_file(filename='test_stock.xlsx'):
    zones = ['Зона A', 'Зона B', 'Зона C']
    floors = [1, 2, 3, 4]
    
    num_products = 100
    
    data = {
        'Зона': [random.choice(zones) for _ in range(num_products)],
        'Место хранения': [f"{random.choice(floors)}-этаж-{random.randint(1, 50)}" for _ in range(num_products)],
        'Бл. М': [''] * num_products,
        'ОС': [''] * num_products,
        'Бл. ОС': [''] * num_products,
        'Артикул': [f'ART-{str(i).zfill(5)}' for i in range(1, num_products + 1)],
        'Наименование': [f'Товар {i}' for i in range(1, num_products + 1)],
        'Характеристики': [f'Характеристика {i}' for i in range(1, num_products + 1)],
        'Кол-во': [random.randint(10, 500) for _ in range(num_products)],
        'Ед-ца': ['шт'] * num_products,
        'В упаковках': [random.randint(1, 20) for _ in range(num_products)],
        'Партия/Серия': [f'Партия-{random.randint(1000, 9999)}' for _ in range(num_products)],
        'Бл. П/С': [''] * num_products,
        'Дата производства': [(datetime.now() - timedelta(days=random.randint(30, 365))).strftime('%d.%m.%Y') for _ in range(num_products)],
        'Годен до': [(datetime.now() + timedelta(days=random.randint(365, 730))).strftime('%d.%m.%Y') for _ in range(num_products)],
        'SN': [''] * num_products,
        'Вид запаса': ['Собственный'] * num_products,
        'Владелец запаса': ['Компания'] * num_products,
        'Заказ': [''] * num_products,
        'Поставщик': [f'Поставщик {random.randint(1, 10)}' for _ in range(num_products)],
    }
    
    df = pd.DataFrame(data)
    
    with pd.ExcelWriter(filename, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='Информация о складском запасе с', index=False)
    
    print(f"Создан тестовый файл сток: {filename}")
    return df


def create_test_shipment_file(stock_df, filename='test_shipment.xlsx'):
    articles = stock_df['Артикул'].tolist()
    names = stock_df['Наименование'].tolist()
    characteristics = stock_df['Характеристики'].tolist()
    
    article_weights = []
    for i, article in enumerate(articles):
        if i < 20:
            weight = random.randint(800, 1500)
        elif i < 50:
            weight = random.randint(100, 300)
        else:
            weight = random.randint(10, 80)
        article_weights.append(weight)
    
    shipments = []
    
    start_date = datetime.now() - timedelta(days=180)
    
    for i, (article, name, char, weight) in enumerate(zip(articles, names, characteristics, article_weights)):
        num_shipments = random.randint(weight // 50, weight // 20)
        
        for _ in range(num_shipments):
            shipment_date = start_date + timedelta(days=random.randint(0, 180),
                                                   hours=random.randint(0, 23),
                                                   minutes=random.randint(0, 59),
                                                   seconds=random.randint(0, 59))
            
            quantity = random.randint(1, 20)
            
            shipments.append({
                'Дебитор': f'Клиент {random.randint(1, 50)}',
                'Дата отгрузки': shipment_date.strftime('%d.%m.%Y %H:%M:%S'),
                'Фактический адрес': f'Адрес {random.randint(1, 100)}',
                'Заказ': f'ЗАК-{random.randint(10000, 99999)}',
                'Артикул': article,
                'Материал': name,
                'Характеристики': char,
                'Количество': quantity,
                'Вид запаса': 'Собственный',
                'Единица измерения': 'шт',
                'Серия': f'Серия-{random.randint(1000, 9999)}',
                'Срок годности': (datetime.now() + timedelta(days=random.randint(365, 730))).strftime('%d.%m.%Y'),
                'Исполнитель': f'Сотрудник {random.randint(1, 15)}'
            })
    
    df = pd.DataFrame(shipments)
    
    with pd.ExcelWriter(filename, engine='openpyxl') as writer:
        df.to_excel(writer, sheet_name='Отчет по отгруженным заказам', index=False)
    
    print(f"Создан тестовый файл отгрузки: {filename} ({len(shipments)} записей)")
    return df


def main():
    print("Создание тестовых данных для ABC-XYZ анализа...")
    print("-" * 50)
    
    stock_df = create_test_stock_file('test_stock.xlsx')
    shipment_df = create_test_shipment_file(stock_df, 'test_shipment.xlsx')
    
    print("-" * 50)
    print("Тестовые данные успешно созданы!")
    print(f"Товаров в стоке: {len(stock_df)}")
    print(f"Записей отгрузок: {len(shipment_df)}")
    print("\nТеперь вы можете запустить приложение:")
    print("  python main.py")
    print("\nИ загрузить файлы:")
    print("  - test_stock.xlsx")
    print("  - test_shipment.xlsx")


if __name__ == "__main__":
    main()
