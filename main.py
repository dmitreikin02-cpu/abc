import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from datetime import datetime
import os
from analyzer import ABCXYZAnalyzer


class WarehouseAnalysisGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("ABC-XYZ Анализ Склада / ABC-XYZ Warehouse Analysis")
        self.root.geometry("1000x700")
        
        self.analyzer = ABCXYZAnalyzer()
        
        self.stock_file_path = None
        self.shipment_file_path = None
        
        self.setup_ui()
    
    def setup_ui(self):
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(2, weight=1)
        
        title_label = ttk.Label(main_frame, text="ABC-XYZ Анализ Склада", 
                               font=('Arial', 16, 'bold'))
        title_label.grid(row=0, column=0, pady=10)
        
        files_frame = ttk.LabelFrame(main_frame, text="Загрузка файлов / Load Files", padding="10")
        files_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=5)
        files_frame.columnconfigure(1, weight=1)
        
        ttk.Button(files_frame, text="📁 Загрузить файл Сток / Load Stock File",
                  command=self.load_stock_file).grid(row=0, column=0, padx=5, pady=5, sticky=tk.W)
        self.stock_label = ttk.Label(files_frame, text="Файл не загружен", foreground="gray")
        self.stock_label.grid(row=0, column=1, padx=5, pady=5, sticky=tk.W)
        
        ttk.Button(files_frame, text="📁 Загрузить отчет по отгрузке / Load Shipment Report",
                  command=self.load_shipment_file).grid(row=1, column=0, padx=5, pady=5, sticky=tk.W)
        self.shipment_label = ttk.Label(files_frame, text="Файл не загружен", foreground="gray")
        self.shipment_label.grid(row=1, column=1, padx=5, pady=5, sticky=tk.W)
        
        analysis_frame = ttk.LabelFrame(main_frame, text="Анализ / Analysis", padding="10")
        analysis_frame.grid(row=2, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        analysis_frame.columnconfigure(0, weight=1)
        analysis_frame.rowconfigure(1, weight=1)
        
        button_frame = ttk.Frame(analysis_frame)
        button_frame.grid(row=0, column=0, pady=5)
        
        ttk.Button(button_frame, text="▶ Выполнить анализ / Perform Analysis",
                  command=self.perform_analysis).grid(row=0, column=0, padx=5)
        ttk.Button(button_frame, text="💾 Экспортировать в Excel / Export to Excel",
                  command=self.export_results).grid(row=0, column=1, padx=5)
        
        self.progress = ttk.Progressbar(analysis_frame, mode='determinate', length=300)
        self.progress.grid(row=1, column=0, pady=5, sticky=(tk.W, tk.E))
        
        self.status_label = ttk.Label(analysis_frame, text="Готов к работе / Ready", 
                                     foreground="green")
        self.status_label.grid(row=2, column=0, pady=5)
        
        results_frame = ttk.LabelFrame(analysis_frame, text="Результаты / Results", padding="5")
        results_frame.grid(row=3, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=5)
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(0, weight=1)
        
        scrollbar_y = ttk.Scrollbar(results_frame, orient=tk.VERTICAL)
        scrollbar_x = ttk.Scrollbar(results_frame, orient=tk.HORIZONTAL)
        
        self.results_text = tk.Text(results_frame, wrap=tk.NONE, height=15,
                                   yscrollcommand=scrollbar_y.set,
                                   xscrollcommand=scrollbar_x.set)
        scrollbar_y.config(command=self.results_text.yview)
        scrollbar_x.config(command=self.results_text.xview)
        
        self.results_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar_y.grid(row=0, column=1, sticky=(tk.N, tk.S))
        scrollbar_x.grid(row=1, column=0, sticky=(tk.W, tk.E))
        
        info_label = ttk.Label(main_frame, 
                              text="Developed for ABC-XYZ Warehouse Analysis | Оптимизация размещения товаров",
                              font=('Arial', 8), foreground="gray")
        info_label.grid(row=3, column=0, pady=5)
    
    def load_stock_file(self):
        file_path = filedialog.askopenfilename(
            title="Выберите файл Сток / Select Stock File",
            filetypes=[("Excel files", "*.xlsx *.xls"), ("All files", "*.*")]
        )
        
        if file_path:
            success, message = self.analyzer.load_stock_file(file_path)
            if success:
                self.stock_file_path = file_path
                self.stock_label.config(text=f"✓ {os.path.basename(file_path)} - {message}", 
                                       foreground="green")
                messagebox.showinfo("Успех / Success", message)
            else:
                self.stock_label.config(text="✗ Ошибка загрузки", foreground="red")
                messagebox.showerror("Ошибка / Error", message)
    
    def load_shipment_file(self):
        file_path = filedialog.askopenfilename(
            title="Выберите отчет по отгрузке / Select Shipment Report",
            filetypes=[("Excel files", "*.xlsx *.xls"), ("All files", "*.*")]
        )
        
        if file_path:
            success, message = self.analyzer.load_shipment_file(file_path)
            if success:
                self.shipment_file_path = file_path
                self.shipment_label.config(text=f"✓ {os.path.basename(file_path)} - {message}",
                                          foreground="green")
                messagebox.showinfo("Успех / Success", message)
            else:
                self.shipment_label.config(text="✗ Ошибка загрузки", foreground="red")
                messagebox.showerror("Ошибка / Error", message)
    
    def update_progress(self, value, status_text):
        self.progress['value'] = value
        self.status_label.config(text=status_text)
        self.root.update_idletasks()
    
    def perform_analysis(self):
        if self.stock_file_path is None or self.shipment_file_path is None:
            messagebox.showwarning("Предупреждение / Warning",
                                 "Пожалуйста, загрузите оба файла / Please load both files")
            return
        
        self.results_text.delete(1.0, tk.END)
        self.progress['value'] = 0
        
        success, message = self.analyzer.perform_analysis(self.update_progress)
        
        if success:
            self.display_results()
            messagebox.showinfo("Успех / Success", message)
        else:
            self.status_label.config(text=f"Ошибка: {message}", foreground="red")
            messagebox.showerror("Ошибка / Error", message)
    
    def display_results(self):
        self.results_text.delete(1.0, tk.END)
        
        self.results_text.insert(tk.END, "=" * 80 + "\n")
        self.results_text.insert(tk.END, "СВОДНАЯ СТАТИСТИКА / SUMMARY STATISTICS\n")
        self.results_text.insert(tk.END, "=" * 80 + "\n\n")
        
        self.results_text.insert(tk.END, "ABC Распределение / ABC Distribution:\n")
        abc_dist = self.analyzer.summary_stats.get('ABC распределение', {})
        for category in ['A', 'B', 'C']:
            count = abc_dist.get(category, 0)
            self.results_text.insert(tk.END, f"  Категория {category}: {count} товаров\n")
        
        self.results_text.insert(tk.END, "\nXYZ Распределение / XYZ Distribution:\n")
        xyz_dist = self.analyzer.summary_stats.get('XYZ распределение', {})
        for category in ['X', 'Y', 'Z']:
            count = xyz_dist.get(category, 0)
            self.results_text.insert(tk.END, f"  Категория {category}: {count} товаров\n")
        
        self.results_text.insert(tk.END, "\nСтатус размещения / Placement Status:\n")
        status_dist = self.analyzer.summary_stats.get('Статус размещения', {})
        for status, count in status_dist.items():
            self.results_text.insert(tk.END, f"  {status}: {count} товаров\n")
        
        self.results_text.insert(tk.END, "\nПриоритет перемещения / Relocation Priority:\n")
        priority_dist = self.analyzer.summary_stats.get('Приоритет перемещения', {})
        for priority in ['Высокий', 'Средний', 'Низкий']:
            count = priority_dist.get(priority, 0)
            self.results_text.insert(tk.END, f"  {priority}: {count} товаров\n")
        
        self.results_text.insert(tk.END, "\n" + "=" * 80 + "\n")
        self.results_text.insert(tk.END, "TOP 10 ТОВАРОВ ТРЕБУЮЩИХ ПЕРЕМЕЩЕНИЯ\n")
        self.results_text.insert(tk.END, "=" * 80 + "\n\n")
        
        relocation_needed = self.analyzer.abc_xyz_df[
            self.analyzer.abc_xyz_df['Статус'] == 'Требует перемещения'
        ].sort_values('Общее количество отгрузок', ascending=False).head(10)
        
        if len(relocation_needed) > 0:
            for idx, row in relocation_needed.iterrows():
                self.results_text.insert(tk.END, 
                    f"Артикул: {row['Артикул']}\n"
                    f"  Наименование: {row['Наименование']}\n"
                    f"  Категория: {row['Категория ABC']}\n"
                    f"  Текущий этаж: {row['Этаж']}\n"
                    f"  Рекомендуемый этаж: {row['Рекомендуемый этаж']}\n"
                    f"  Приоритет: {row['Приоритет перемещения']}\n"
                    f"  Количество отгрузок: {row['Общее количество отгрузок']}\n\n"
                )
        else:
            self.results_text.insert(tk.END, "Нет товаров, требующих перемещения\n")
        
        self.status_label.config(text="Анализ завершен / Analysis Complete", foreground="green")
    
    def export_results(self):
        if self.analyzer.abc_xyz_df is None:
            messagebox.showwarning("Предупреждение / Warning",
                                 "Сначала выполните анализ / Please perform analysis first")
            return
        
        file_path = filedialog.asksaveasfilename(
            title="Сохранить отчет / Save Report",
            defaultextension=".xlsx",
            filetypes=[("Excel files", "*.xlsx"), ("All files", "*.*")],
            initialfile=f"ABC-XYZ_Analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx"
        )
        
        if file_path:
            success, message = self.analyzer.export_to_excel(file_path)
            if success:
                messagebox.showinfo("Успех / Success", 
                                  f"{message}\n\nГрафики сохранены: {file_path.replace('.xlsx', '_charts.png')}")
            else:
                messagebox.showerror("Ошибка / Error", message)


def main():
    root = tk.Tk()
    app = WarehouseAnalysisGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()
