import sys
from PyQt6.QtWidgets import (
    QApplication, QWidget, QPushButton, 
    QLineEdit, QTableWidget, QTableWidgetItem, 
    QVBoxLayout, QHBoxLayout, QSpinBox,
    QComboBox, QMessageBox
    )

from PyQt6.QtCore import Qt
from homework_7 import Database

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Мои игры")
        self.resize(700, 500)
        self.db = Database()
        self.init_ui()
        self.load_table()

    def init_ui(self):
        self.search = QLineEdit()
        self.search.setPlaceholderText("Поиск")
        self.search.textChanged.connect(self.on_search)

        self.table = QTableWidget()
        self.table.setColumnCount(5)
        self.table.setHorizontalHeaderLabels(["№", "Название", "Оценка", "Автор", "Жанр"])
        self.table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)

        self.name = QLineEdit()
        self.name.setPlaceholderText("Название")

        self.author = QLineEdit()
        self.author.setPlaceholderText("Автор")

        self.spin = QSpinBox()
        self.spin.setRange(1, 10)

        self.combo = QComboBox()
        self.combo.addItems(["Песочница", "Хоррор", "Шутер", "Экшен", "Платформер", "Приключение"])

        self.updat = QPushButton("Сохранить")
        self.updat.clicked.connect(self.on_update)

        self.delete = QPushButton("Отмена")
        self.delete.clicked.connect(self.on_delete)

        layout = QVBoxLayout()
        form = QHBoxLayout()

        layout.addWidget(self.search)
        layout.addWidget(self.table)
        form.addWidget(self.name)
        form.addWidget(self.author)
        form.addWidget(self.spin)
        form.addWidget(self.combo)
        form.addWidget(self.updat)
        form.addWidget(self.delete)
        layout.addLayout(form)
        self.setLayout(layout)

    def load_table(self, rows=None):
        if rows is None:
            rows = self.db.get_all()
        self.table.setRowCount(len(rows))
        for i, row in enumerate(rows):
            for j, val in enumerate([row["id"], row["name"], row["rating"],
                                     row["author"], row["genre"]]):
                 item = QTableWidgetItem(str(val)) 
                 item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)              
                 self.table.setItem(i, j, item)

    def on_search(self, name: str):
            if name.strip():
                 self.load_table(self.db.search(name.strip()))
            else:
                 self.load_table()

    def search_line(self, item):
        row = item.row()
        self.name.setText(self.table.item(row, 1).text())
        self.spin.setValue(int(self.table.item(row, 2).text()))
        self.author.setText(self.table.item(row, 3).text())
        self.combo.setCurrentText(self.table.item(row, 4).text())

    def on_update(self):
        name = self.name.text().strip()
        author = self.author.text().strip()
        
        if not name or not author:
            QMessageBox.warning(self, "Ошибка", "Введите название или имя автора!")
            return

        selected_items = self.table.selectedItems()
        
        if not selected_items:
            self.db.add(name, self.spin.value(), author, self.combo.currentText())
        else:
            row = self.table.currentRow()
            game_id = int(self.table.item(row, 0).text())
            self.db.update(game_id, name, self.spin.value(), author, self.combo.currentText())
        
        self.load_table()
        self.clear()

    def clear(self):
        self.name.clear()
        self.author.clear()
        self.spin.setValue(1)
        self.table.clearSelection()

    def on_delete(self):
        selected_items = self.table.selectedItems()
        
        if not selected_items:
            reply = QMessageBox.question(
                self, "ВНИМАНИЕ!", "Вы хотите очистить форму?",
                QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
            )
            if reply == QMessageBox.StandardButton.Yes:
                self.db.delete()
                self.load_table()
            return

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())

if __name__ == '__main__':
    main()
