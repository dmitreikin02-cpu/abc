# ABC-XYZ Warehouse Analysis Application

[English](#english) | [Русский](#russian)

---

<a name="english"></a>
## 🇬🇧 English

### Overview

A desktop application with a graphical user interface (GUI) for ABC-XYZ analysis of warehouse data and storage optimization. The application helps warehouse managers optimize product placement based on turnover frequency and demand stability.

### Features

#### Core Analysis
- **ABC Analysis**: Categorizes products by shipment volume
  - Category A: 80% of total shipments (most frequent items)
  - Category B: 15% of total shipments
  - Category C: 5% of total shipments (rare items)

- **XYZ Analysis**: Categorizes products by demand stability
  - Category X: Coefficient of variation < 10% (stable demand)
  - Category Y: Coefficient of variation 10-25% (variable demand)
  - Category Z: Coefficient of variation > 25% (unstable demand)

#### Storage Optimization
- Extracts floor number from storage location data
- Matches ABC categories with current placement
- Provides recommendations: Category A items should be on lower floors (floor 1)
- Identifies misplaced items (high-turnover items on upper floors)

#### Output Reports
The application generates an Excel file with multiple worksheets:

1. **ABC-XYZ Analysis Sheet**
   - Product code, name, characteristics
   - Total shipment quantity
   - ABC category, XYZ category, combined category
   - Coefficient of variation

2. **Placement Analysis Sheet**
   - Product code, name
   - Current storage location and floor
   - ABC category
   - Recommended floor
   - Status (OK / Requires relocation)
   - Relocation priority (high/medium/low)

3. **Summary Statistics Sheet**
   - Distribution by ABC-XYZ categories
   - Number of products per floor
   - Placement mismatch statistics

#### Visualizations
- ABC category distribution chart
- Floor distribution vs ABC category chart
- ABC-XYZ matrix heatmap (9 categories)
- Relocation priority diagram

#### Additional Features
- Filter by categories
- Search by product code
- Export relocation recommendations
- Error handling and data validation
- Progress bar for long operations
- Bilingual interface support

### Input Data Format

**File 1: "Stock"** - Sheet "Информация о складском запасе с"
- Columns: Zone, Storage Location, Block M, OS, Block OS, Product Code, Name, Characteristics, Quantity, Unit, In packages, Batch/Series, Block B/S, Production Date, Best Before, SN, Stock Type, Stock Owner, Order, Supplier

**File 2: "Shipment Report"** - Sheet "Отчет по отгруженным заказам"
- Columns: Debtor, Shipment Date, Actual Address, Order, Product Code, Material, Characteristics, Quantity, Stock Type, Unit of Measurement, Series, Expiration Date, Executor
- Note: "Shipment Date" format: "14.01.2025 12:41:21"

### Storage Optimization Logic

**Floor Recommendations:**
- Category A → Floor 1 (quick access)
- Category B → Floors 1-2 (medium access)
- Category C → Floor 2+ (upper floors acceptable)

**Relocation Priority:**
- High: Category A on floor 3+ or Category B on floor 4+
- Medium: Category A on floor 2 or Category B on floor 3
- Low: Other mismatches

### Technical Requirements

- **Python Version**: 3.8+
- **Dependencies**:
  - pandas
  - openpyxl
  - tkinter (or PyQt5)
  - matplotlib
  - seaborn

### Installation

```bash
# Clone the repository
git clone <repository-url>
cd abc-xyz-warehouse-analysis

# Create a virtual environment
python -m venv venv

# Activate the virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### Usage

#### Running the Application

```bash
python main.py
```

#### Creating Test Data (Optional)

To generate sample data for testing:

```bash
python create_test_data.py
```

This will create two Excel files:
- `test_stock.xlsx` - Sample stock inventory with 100 products
- `test_shipment.xlsx` - Sample shipment records

#### Application Workflow

1. Click "📁 Загрузить файл Сток / Load Stock File" to load the warehouse inventory Excel file
2. Click "📁 Загрузить отчет по отгрузке / Load Shipment Report" to load the shipment data Excel file
3. Click "▶ Выполнить анализ / Perform Analysis" to run the ABC-XYZ analysis
4. Review results in the preview area (summary statistics and top products requiring relocation)
5. Click "💾 Экспортировать в Excel / Export to Excel" to save the results

The application will generate:
- An Excel file with three sheets: ABC-XYZ Analysis, Placement Analysis, and Summary Statistics
- A PNG file with four visualization charts

### Project Status

✅ **Completed** - Application is fully functional and ready to use.

### License

[Add license information]

---

<a name="russian"></a>
## 🇷🇺 Русский

### Обзор

Настольное приложение с графическим интерфейсом (GUI) для ABC-XYZ анализа складских данных и оптимизации размещения товаров. Приложение помогает менеджерам склада оптимизировать размещение товаров на основе частоты оборачиваемости и стабильности спроса.

### Функциональность

#### Основной анализ
- **ABC Анализ**: Категоризация товаров по объему отгрузок
  - Категория A: 80% от общего количества отгрузок (самые частые)
  - Категория B: 15% от общего количества
  - Категория C: 5% от общего количества (редкие)

- **XYZ Анализ**: Категоризация товаров по стабильности спроса
  - Категория X: Коэффициент вариации < 10% (стабильный спрос)
  - Категория Y: Коэффициент вариации 10-25% (переменный спрос)
  - Категория Z: Коэффициент вариации > 25% (нестабильный спрос)

#### Оптимизация размещения
- Извлечение номера этажа из данных о месте хранения
- Сопоставление категорий ABC с текущим размещением
- Предоставление рекомендаций: товары категории A должны быть на нижних этажах (1 этаж)
- Выявление неправильно размещенных товаров (высокооборачиваемые товары на верхних этажах)

#### Выходные отчеты
Приложение генерирует Excel файл с несколькими листами:

1. **Лист ABC-XYZ Анализ**
   - Артикул, наименование, характеристики
   - Общее количество отгрузок
   - Категория ABC, категория XYZ, комбинированная категория
   - Коэффициент вариации

2. **Лист Анализ размещения**
   - Артикул, наименование
   - Текущее место хранения и этаж
   - Категория ABC
   - Рекомендуемый этаж
   - Статус (OK / Требует перемещения)
   - Приоритет перемещения (высокий/средний/низкий)

3. **Лист Сводная статистика**
   - Распределение по категориям ABC-XYZ
   - Количество артикулов по этажам
   - Статистика несоответствий размещения

#### Визуализация
- График распределения ABC категорий
- График распределения по этажам vs категории ABC
- Тепловая карта ABC-XYZ матрицы (9 категорий)
- Диаграмма приоритетов перемещения

#### Дополнительный функционал
- Фильтрация по категориям
- Поиск по артикулу
- Экспорт рекомендаций для перемещения
- Обработка ошибок и валидация данных
- Прогресс-бар для длительных операций
- Поддержка двуязычного интерфейса

### Формат входных данных

**Файл 1: "Сток"** - Лист "Информация о складском запасе с"
- Столбцы: Зона, Место хранения, Бл. М, ОС, Бл. ОС, Артикул, Наименование, Характеристики, Кол-во, Ед-ца, В упаковках, Партия/Серия, Бл. П/С, Дата производства, Годен до, SN, Вид запаса, Владелец запаса, Заказ, Поставщик

**Файл 2: "Отчет по отгрузке"** - Лист "Отчет по отгруженным заказам"
- Столбцы: Дебитор, Дата отгрузки, Фактический адрес, Заказ, Артикул, Материал, Характеристики, Количество, Вид запаса, Единица измерения, Серия, Срок годности, Исполнитель
- Примечание: формат "Дата отгрузки": "14.01.2025 12:41:21"

### Логика оптимизации размещения

**Рекомендации по этажам:**
- Категория A → Этаж 1 (быстрый доступ)
- Категория B → Этажи 1-2 (средний доступ)
- Категория C → Этаж 2+ (допустимо на верхних этажах)

**Приоритет перемещения:**
- Высокий: Категория A на этаже 3+ или Категория B на этаже 4+
- Средний: Категория A на этаже 2 или Категория B на этаже 3
- Низкий: Остальные несоответствия

### Технические требования

- **Версия Python**: 3.8+
- **Зависимости**:
  - pandas
  - openpyxl
  - tkinter (или PyQt5)
  - matplotlib
  - seaborn

### Установка

```bash
# Клонирование репозитория
git clone <repository-url>
cd abc-xyz-warehouse-analysis

# Создание виртуального окружения
python -m venv venv

# Активация виртуального окружения
# На Windows:
venv\Scripts\activate
# На macOS/Linux:
source venv/bin/activate

# Установка зависимостей
pip install -r requirements.txt
```

### Использование

#### Запуск приложения

```bash
python main.py
```

#### Создание тестовых данных (опционально)

Для генерации тестовых данных:

```bash
python create_test_data.py
```

Это создаст два Excel файла:
- `test_stock.xlsx` - Тестовый складской запас со 100 товарами
- `test_shipment.xlsx` - Тестовые записи отгрузок

#### Рабочий процесс приложения

1. Нажмите "📁 Загрузить файл Сток / Load Stock File" для загрузки Excel файла складского запаса
2. Нажмите "📁 Загрузить отчет по отгрузке / Load Shipment Report" для загрузки данных об отгрузках
3. Нажмите "▶ Выполнить анализ / Perform Analysis" для запуска ABC-XYZ анализа
4. Просмотрите результаты в области предпросмотра (сводная статистика и товары, требующие перемещения)
5. Нажмите "💾 Экспортировать в Excel / Export to Excel" для сохранения результатов

Приложение создаст:
- Excel файл с тремя листами: ABC-XYZ Анализ, Анализ размещения и Сводная статистика
- PNG файл с четырьмя графиками визуализации

### Статус проекта

✅ **Завершено** - Приложение полностью функционально и готово к использованию.

### Лицензия

[Добавьте информацию о лицензии]

---

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

For issues and questions, please open an issue in the repository.
