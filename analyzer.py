import pandas as pd
import numpy as np
from datetime import datetime
import re
import matplotlib.pyplot as plt
import seaborn as sns


class ABCXYZAnalyzer:
    def __init__(self):
        self.stock_df = None
        self.shipment_df = None
        self.abc_xyz_df = None
        self.placement_df = None
        self.summary_stats = {}
        self.language = 'ru'
    
    def load_stock_file(self, file_path):
        try:
            df = pd.read_excel(file_path, sheet_name=None)
            
            for sheet_name in df.keys():
                if 'складском запасе' in sheet_name.lower() or 'stock' in sheet_name.lower():
                    self.stock_df = df[sheet_name]
                    break
            
            if self.stock_df is None and len(df) > 0:
                self.stock_df = list(df.values())[0]
            
            if self.stock_df is not None:
                self.stock_df.columns = self.stock_df.columns.str.strip()
                return True, f"Загружено {len(self.stock_df)} записей"
            return False, "Не удалось найти данные в файле"
        except Exception as e:
            return False, f"Ошибка загрузки: {str(e)}"
    
    def load_shipment_file(self, file_path):
        try:
            df = pd.read_excel(file_path, sheet_name=None)
            
            for sheet_name in df.keys():
                if 'отгруз' in sheet_name.lower() or 'shipment' in sheet_name.lower():
                    self.shipment_df = df[sheet_name]
                    break
            
            if self.shipment_df is None and len(df) > 0:
                self.shipment_df = list(df.values())[0]
            
            if self.shipment_df is not None:
                self.shipment_df.columns = self.shipment_df.columns.str.strip()
                return True, f"Загружено {len(self.shipment_df)} записей"
            return False, "Не удалось найти данные в файле"
        except Exception as e:
            return False, f"Ошибка загрузки: {str(e)}"
    
    def extract_floor_number(self, location):
        if pd.isna(location):
            return None
        location_str = str(location)
        
        match = re.search(r'(\d+)[.-]?этаж', location_str.lower())
        if match:
            return int(match.group(1))
        
        match = re.search(r'этаж[^\d]*(\d+)', location_str.lower())
        if match:
            return int(match.group(1))
        
        match = re.search(r'^(\d+)[.-]', location_str)
        if match:
            return int(match.group(1))
        
        match = re.search(r'[Ff](\d+)', location_str)
        if match:
            return int(match.group(1))
        
        return None
    
    def perform_abc_analysis(self, shipment_quantities):
        total_quantity = shipment_quantities.sum()
        shipment_quantities_sorted = shipment_quantities.sort_values(ascending=False)
        cumsum = shipment_quantities_sorted.cumsum()
        cumsum_pct = (cumsum / total_quantity) * 100
        
        abc_category = pd.Series(index=shipment_quantities.index, dtype=str)
        
        for article in cumsum_pct.index:
            pct = cumsum_pct[article]
            if pct <= 80:
                abc_category[article] = 'A'
            elif pct <= 95:
                abc_category[article] = 'B'
            else:
                abc_category[article] = 'C'
        
        return abc_category
    
    def perform_xyz_analysis(self, article_code):
        article_shipments = self.shipment_df[
            self.shipment_df['Артикул'] == article_code
        ].copy()
        
        if len(article_shipments) < 2:
            return 'Z', 100.0
        
        article_shipments['Дата отгрузки'] = pd.to_datetime(
            article_shipments['Дата отгрузки'],
            format='%d.%m.%Y %H:%M:%S',
            errors='coerce'
        )
        
        article_shipments = article_shipments.dropna(subset=['Дата отгрузки'])
        
        if len(article_shipments) < 2:
            return 'Z', 100.0
        
        article_shipments['Период'] = article_shipments['Дата отгрузки'].dt.to_period('M')
        monthly_shipments = article_shipments.groupby('Период')['Количество'].sum()
        
        if len(monthly_shipments) < 2:
            return 'Z', 100.0
        
        mean = monthly_shipments.mean()
        std = monthly_shipments.std()
        
        if mean == 0:
            return 'Z', 100.0
        
        cv = (std / mean) * 100
        
        if cv < 10:
            return 'X', cv
        elif cv < 25:
            return 'Y', cv
        else:
            return 'Z', cv
    
    def get_recommended_floor(self, abc_category):
        if abc_category == 'A':
            return 1
        elif abc_category == 'B':
            return 1
        else:
            return 2
    
    def get_relocation_priority(self, abc_category, current_floor):
        if pd.isna(current_floor):
            return 'Низкий'
        
        current_floor = int(current_floor)
        
        if abc_category == 'A' and current_floor >= 3:
            return 'Высокий'
        elif abc_category == 'B' and current_floor >= 4:
            return 'Высокий'
        elif abc_category == 'A' and current_floor == 2:
            return 'Средний'
        elif abc_category == 'B' and current_floor == 3:
            return 'Средний'
        else:
            return 'Низкий'
    
    def perform_analysis(self, progress_callback=None):
        if self.stock_df is None or self.shipment_df is None:
            return False, "Необходимо загрузить оба файла"
        
        try:
            if progress_callback:
                progress_callback(10, "Подготовка данных...")
            
            shipment_quantities = self.shipment_df.groupby('Артикул')['Количество'].sum()
            
            if progress_callback:
                progress_callback(20, "Выполнение ABC анализа...")
            
            abc_categories = self.perform_abc_analysis(shipment_quantities)
            
            if progress_callback:
                progress_callback(40, "Выполнение XYZ анализа...")
            
            results = []
            unique_articles = shipment_quantities.index.tolist()
            
            for idx, article in enumerate(unique_articles):
                xyz_category, cv = self.perform_xyz_analysis(article)
                
                stock_info = self.stock_df[self.stock_df['Артикул'] == article]
                
                if not stock_info.empty:
                    name = stock_info.iloc[0].get('Наименование', '')
                    characteristics = stock_info.iloc[0].get('Характеристики', '')
                    location = stock_info.iloc[0].get('Место хранения', '')
                else:
                    name = ''
                    characteristics = ''
                    location = ''
                
                results.append({
                    'Артикул': article,
                    'Наименование': name,
                    'Характеристики': characteristics,
                    'Общее количество отгрузок': shipment_quantities[article],
                    'Категория ABC': abc_categories[article],
                    'Категория XYZ': xyz_category,
                    'Комбинированная категория': f"{abc_categories[article]}{xyz_category}",
                    'Коэффициент вариации': round(cv, 2),
                    'Место хранения': location
                })
                
                if progress_callback and idx % 10 == 0:
                    progress = 40 + int((idx / len(unique_articles)) * 30)
                    progress_callback(progress, f"Анализ товара {idx+1}/{len(unique_articles)}...")
            
            self.abc_xyz_df = pd.DataFrame(results)
            
            if progress_callback:
                progress_callback(70, "Анализ размещения...")
            
            self.abc_xyz_df['Этаж'] = self.abc_xyz_df['Место хранения'].apply(
                self.extract_floor_number
            )
            
            self.abc_xyz_df['Рекомендуемый этаж'] = self.abc_xyz_df['Категория ABC'].apply(
                self.get_recommended_floor
            )
            
            self.abc_xyz_df['Приоритет перемещения'] = self.abc_xyz_df.apply(
                lambda row: self.get_relocation_priority(row['Категория ABC'], row['Этаж']),
                axis=1
            )
            
            self.abc_xyz_df['Статус'] = self.abc_xyz_df.apply(
                lambda row: 'OK' if pd.isna(row['Этаж']) or 
                           row['Этаж'] <= row['Рекомендуемый этаж'] or
                           row['Приоритет перемещения'] == 'Низкий'
                           else 'Требует перемещения',
                axis=1
            )
            
            if progress_callback:
                progress_callback(90, "Подготовка сводной статистики...")
            
            self.calculate_summary_statistics()
            
            if progress_callback:
                progress_callback(100, "Анализ завершен!")
            
            return True, f"Анализ завершен. Обработано {len(self.abc_xyz_df)} товаров"
        
        except Exception as e:
            return False, f"Ошибка при анализе: {str(e)}"
    
    def calculate_summary_statistics(self):
        self.summary_stats = {}
        
        abc_dist = self.abc_xyz_df['Категория ABC'].value_counts().to_dict()
        self.summary_stats['ABC распределение'] = abc_dist
        
        xyz_dist = self.abc_xyz_df['Категория XYZ'].value_counts().to_dict()
        self.summary_stats['XYZ распределение'] = xyz_dist
        
        combined_dist = self.abc_xyz_df['Комбинированная категория'].value_counts().to_dict()
        self.summary_stats['ABC-XYZ распределение'] = combined_dist
        
        floor_dist = self.abc_xyz_df['Этаж'].value_counts().to_dict()
        self.summary_stats['Распределение по этажам'] = floor_dist
        
        status_dist = self.abc_xyz_df['Статус'].value_counts().to_dict()
        self.summary_stats['Статус размещения'] = status_dist
        
        priority_dist = self.abc_xyz_df['Приоритет перемещения'].value_counts().to_dict()
        self.summary_stats['Приоритет перемещения'] = priority_dist
    
    def export_to_excel(self, file_path, include_charts=True):
        try:
            with pd.ExcelWriter(file_path, engine='openpyxl') as writer:
                abc_xyz_export = self.abc_xyz_df[[
                    'Артикул', 'Наименование', 'Характеристики',
                    'Общее количество отгрузок', 'Категория ABC', 'Категория XYZ',
                    'Комбинированная категория', 'Коэффициент вариации'
                ]].copy()
                abc_xyz_export.to_excel(writer, sheet_name='ABC-XYZ Анализ', index=False)
                
                placement_export = self.abc_xyz_df[[
                    'Артикул', 'Наименование', 'Место хранения', 'Этаж',
                    'Категория ABC', 'Рекомендуемый этаж', 'Статус', 'Приоритет перемещения'
                ]].copy()
                placement_export.to_excel(writer, sheet_name='Анализ размещения', index=False)
                
                summary_rows = []
                
                summary_rows.append(['=== Распределение ABC ===', ''])
                for category, count in sorted(self.summary_stats.get('ABC распределение', {}).items()):
                    summary_rows.append([f'Категория {category}', count])
                
                summary_rows.append(['', ''])
                summary_rows.append(['=== Распределение XYZ ===', ''])
                for category, count in sorted(self.summary_stats.get('XYZ распределение', {}).items()):
                    summary_rows.append([f'Категория {category}', count])
                
                summary_rows.append(['', ''])
                summary_rows.append(['=== Распределение ABC-XYZ ===', ''])
                for category, count in sorted(self.summary_stats.get('ABC-XYZ распределение', {}).items()):
                    summary_rows.append([category, count])
                
                summary_rows.append(['', ''])
                summary_rows.append(['=== Распределение по этажам ===', ''])
                for floor, count in sorted(self.summary_stats.get('Распределение по этажам', {}).items()):
                    if pd.notna(floor):
                        summary_rows.append([f'Этаж {int(floor)}', count])
                
                summary_rows.append(['', ''])
                summary_rows.append(['=== Статус размещения ===', ''])
                for status, count in self.summary_stats.get('Статус размещения', {}).items():
                    summary_rows.append([status, count])
                
                summary_rows.append(['', ''])
                summary_rows.append(['=== Приоритет перемещения ===', ''])
                priority_order = ['Высокий', 'Средний', 'Низкий']
                for priority in priority_order:
                    count = self.summary_stats.get('Приоритет перемещения', {}).get(priority, 0)
                    summary_rows.append([priority, count])
                
                summary_df = pd.DataFrame(summary_rows, columns=['Параметр', 'Значение'])
                summary_df.to_excel(writer, sheet_name='Сводная статистика', index=False)
            
            if include_charts:
                self.create_visualization_charts(file_path.replace('.xlsx', '_charts.png'))
            
            return True, f"Отчет сохранен: {file_path}"
        
        except Exception as e:
            return False, f"Ошибка при экспорте: {str(e)}"
    
    def create_visualization_charts(self, file_path):
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))
        fig.suptitle('ABC-XYZ Анализ - Визуализация', fontsize=16, fontweight='bold')
        
        abc_counts = self.abc_xyz_df['Категория ABC'].value_counts().sort_index()
        axes[0, 0].bar(abc_counts.index, abc_counts.values, color=['#e74c3c', '#f39c12', '#2ecc71'])
        axes[0, 0].set_title('Распределение ABC категорий')
        axes[0, 0].set_xlabel('Категория')
        axes[0, 0].set_ylabel('Количество товаров')
        for i, v in enumerate(abc_counts.values):
            axes[0, 0].text(i, v, str(v), ha='center', va='bottom')
        
        floor_abc_pivot = pd.crosstab(
            self.abc_xyz_df['Этаж'],
            self.abc_xyz_df['Категория ABC']
        )
        floor_abc_pivot.plot(kind='bar', stacked=True, ax=axes[0, 1], 
                            color=['#e74c3c', '#f39c12', '#2ecc71'])
        axes[0, 1].set_title('Распределение по этажам vs ABC категории')
        axes[0, 1].set_xlabel('Этаж')
        axes[0, 1].set_ylabel('Количество товаров')
        axes[0, 1].legend(title='Категория ABC')
        axes[0, 1].tick_params(axis='x', rotation=0)
        
        abc_xyz_matrix = pd.crosstab(
            self.abc_xyz_df['Категория ABC'],
            self.abc_xyz_df['Категория XYZ']
        )
        sns.heatmap(abc_xyz_matrix, annot=True, fmt='d', cmap='YlOrRd', 
                   ax=axes[1, 0], cbar_kws={'label': 'Количество товаров'})
        axes[1, 0].set_title('Тепловая карта ABC-XYZ матрицы')
        axes[1, 0].set_xlabel('Категория XYZ')
        axes[1, 0].set_ylabel('Категория ABC')
        
        priority_counts = self.abc_xyz_df['Приоритет перемещения'].value_counts()
        priority_order = ['Высокий', 'Средний', 'Низкий']
        priority_counts = priority_counts.reindex(priority_order, fill_value=0)
        colors = ['#e74c3c', '#f39c12', '#95a5a6']
        axes[1, 1].pie(priority_counts.values, labels=priority_counts.index, 
                      autopct='%1.1f%%', startangle=90, colors=colors)
        axes[1, 1].set_title('Приоритеты перемещения')
        
        plt.tight_layout()
        plt.savefig(file_path, dpi=300, bbox_inches='tight')
        plt.close()
