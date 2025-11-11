from analyzer import ABCXYZAnalyzer


def main():
    print("=" * 70)
    print("ABC-XYZ WAREHOUSE ANALYSIS - EXAMPLE USAGE")
    print("=" * 70)
    print()
    
    analyzer = ABCXYZAnalyzer()
    
    print("Step 1: Generate test data...")
    import create_test_data
    create_test_data.main()
    print()
    
    print("Step 2: Load stock file...")
    success, message = analyzer.load_stock_file('test_stock.xlsx')
    print(f"  {'✓' if success else '✗'} {message}")
    print()
    
    print("Step 3: Load shipment file...")
    success, message = analyzer.load_shipment_file('test_shipment.xlsx')
    print(f"  {'✓' if success else '✗'} {message}")
    print()
    
    print("Step 4: Perform analysis...")
    def show_progress(value, text):
        if value % 25 == 0 or value == 100:
            print(f"  [{value:3d}%] {text}")
    
    success, message = analyzer.perform_analysis(show_progress)
    print(f"  {'✓' if success else '✗'} {message}")
    print()
    
    print("Step 5: Display results...")
    print("-" * 70)
    print("ABC Distribution:")
    abc_dist = analyzer.summary_stats.get('ABC распределение', {})
    for cat in ['A', 'B', 'C']:
        count = abc_dist.get(cat, 0)
        pct = (count / len(analyzer.abc_xyz_df)) * 100
        print(f"  Category {cat}: {count:3d} items ({pct:5.1f}%)")
    
    print()
    print("XYZ Distribution:")
    xyz_dist = analyzer.summary_stats.get('XYZ распределение', {})
    for cat in ['X', 'Y', 'Z']:
        count = xyz_dist.get(cat, 0)
        pct = (count / len(analyzer.abc_xyz_df)) * 100
        print(f"  Category {cat}: {count:3d} items ({pct:5.1f}%)")
    
    print()
    print("Placement Status:")
    status_dist = analyzer.summary_stats.get('Статус размещения', {})
    for status, count in status_dist.items():
        pct = (count / len(analyzer.abc_xyz_df)) * 100
        print(f"  {status}: {count:3d} items ({pct:5.1f}%)")
    
    print()
    print("Relocation Priority:")
    priority_dist = analyzer.summary_stats.get('Приоритет перемещения', {})
    for priority in ['Высокий', 'Средний', 'Низкий']:
        count = priority_dist.get(priority, 0)
        pct = (count / len(analyzer.abc_xyz_df)) * 100
        print(f"  {priority}: {count:3d} items ({pct:5.1f}%)")
    
    print("-" * 70)
    print()
    
    print("Step 6: Export results...")
    success, message = analyzer.export_to_excel('example_output.xlsx')
    print(f"  {'✓' if success else '✗'} {message}")
    print(f"  ✓ Charts saved: example_output_charts.png")
    print()
    
    print("=" * 70)
    print("EXAMPLE COMPLETED SUCCESSFULLY!")
    print("=" * 70)
    print()
    print("Files created:")
    print("  - test_stock.xlsx           (input: stock inventory)")
    print("  - test_shipment.xlsx        (input: shipment records)")
    print("  - example_output.xlsx       (output: analysis report)")
    print("  - example_output_charts.png (output: visualizations)")
    print()
    print("To run the GUI application:")
    print("  python main.py")
    print()


if __name__ == "__main__":
    main()
