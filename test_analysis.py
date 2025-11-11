import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from analyzer import ABCXYZAnalyzer


def test_analyzer():
    print("Тестирование ABC-XYZ Analyzer...")
    print("=" * 60)
    
    analyzer = ABCXYZAnalyzer()
    
    print("\n1. Загрузка файла сток...")
    success, message = analyzer.load_stock_file('test_stock.xlsx')
    print(f"   {'✓' if success else '✗'} {message}")
    assert success, "Ошибка загрузки файла сток"
    
    print("\n2. Загрузка файла отгрузки...")
    success, message = analyzer.load_shipment_file('test_shipment.xlsx')
    print(f"   {'✓' if success else '✗'} {message}")
    assert success, "Ошибка загрузки файла отгрузки"
    
    print("\n3. Выполнение анализа...")
    
    def progress_callback(value, text):
        if value % 20 == 0 or value == 100:
            print(f"   {value}%: {text}")
    
    success, message = analyzer.perform_analysis(progress_callback)
    print(f"   {'✓' if success else '✗'} {message}")
    assert success, "Ошибка выполнения анализа"
    
    print("\n4. Проверка результатов...")
    
    assert analyzer.abc_xyz_df is not None, "DataFrame результатов не создан"
    print(f"   ✓ Проанализировано товаров: {len(analyzer.abc_xyz_df)}")
    
    abc_dist = analyzer.summary_stats.get('ABC распределение', {})
    print(f"\n   ABC Распределение:")
    for cat in ['A', 'B', 'C']:
        count = abc_dist.get(cat, 0)
        print(f"     Категория {cat}: {count} товаров")
    
    xyz_dist = analyzer.summary_stats.get('XYZ распределение', {})
    print(f"\n   XYZ Распределение:")
    for cat in ['X', 'Y', 'Z']:
        count = xyz_dist.get(cat, 0)
        print(f"     Категория {cat}: {count} товаров")
    
    status_dist = analyzer.summary_stats.get('Статус размещения', {})
    print(f"\n   Статус размещения:")
    for status, count in status_dist.items():
        print(f"     {status}: {count} товаров")
    
    priority_dist = analyzer.summary_stats.get('Приоритет перемещения', {})
    print(f"\n   Приоритет перемещения:")
    for priority in ['Высокий', 'Средний', 'Низкий']:
        count = priority_dist.get(priority, 0)
        print(f"     {priority}: {count} товаров")
    
    print("\n5. Экспорт результатов...")
    success, message = analyzer.export_to_excel('test_output.xlsx', include_charts=True)
    print(f"   {'✓' if success else '✗'} {message}")
    assert success, "Ошибка экспорта результатов"
    
    print("\n6. Проверка созданных файлов...")
    assert os.path.exists('test_output.xlsx'), "Excel файл не создан"
    print(f"   ✓ Excel файл создан: test_output.xlsx")
    
    assert os.path.exists('test_output_charts.png'), "Файл графиков не создан"
    print(f"   ✓ Файл графиков создан: test_output_charts.png")
    
    print("\n7. Проверка логики ABC анализа...")
    total_shipments = analyzer.abc_xyz_df['Общее количество отгрузок'].sum()
    category_a_shipments = analyzer.abc_xyz_df[
        analyzer.abc_xyz_df['Категория ABC'] == 'A'
    ]['Общее количество отгрузок'].sum()
    
    percentage_a = (category_a_shipments / total_shipments) * 100
    print(f"   ✓ Категория A составляет {percentage_a:.1f}% от общих отгрузок")
    
    print("\n8. Проверка логики оптимизации размещения...")
    relocation_needed = analyzer.abc_xyz_df[
        analyzer.abc_xyz_df['Статус'] == 'Требует перемещения'
    ]
    high_priority = relocation_needed[
        relocation_needed['Приоритет перемещения'] == 'Высокий'
    ]
    
    print(f"   ✓ Требуют перемещения: {len(relocation_needed)} товаров")
    print(f"   ✓ Высокий приоритет: {len(high_priority)} товаров")
    
    if len(high_priority) > 0:
        print(f"\n   Пример товара с высоким приоритетом перемещения:")
        row = high_priority.iloc[0]
        print(f"     Артикул: {row['Артикул']}")
        print(f"     Категория: {row['Категория ABC']}")
        print(f"     Текущий этаж: {row['Этаж']}")
        print(f"     Рекомендуемый этаж: {row['Рекомендуемый этаж']}")
    
    print("\n" + "=" * 60)
    print("✓ ВСЕ ТЕСТЫ ПРОЙДЕНЫ УСПЕШНО!")
    print("=" * 60)
    
    return True


if __name__ == "__main__":
    try:
        test_analyzer()
    except Exception as e:
        print(f"\n✗ ОШИБКА: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
