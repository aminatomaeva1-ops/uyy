import tkinter as tk
from tkinter import messagebox
from datetime import date, datetime, timedelta


class Book:
    def __init__(self, title, author, count):
        self.title = title
        self.author = author
        self.count = count

    def info(self):
        return f"{self.title} | {self.author} | в наличии: {self.count}"


class Order:
    def __init__(self, book, reader, return_date):
        self.book = book
        self.reader = reader
        self.return_date = return_date

    def needs_reminder(self):
        return self.return_date <= date.today() + timedelta(days=2)

    def info(self):
        day = self.return_date.strftime("%d.%m.%Y")
        return f"{self.book.title} | {self.reader} | вернуть до {day}"


class Library:
    def __init__(self):
        self.books = [
            Book("Война и мир", "Л. Толстой", 3),
            Book("Преступление и наказание", "Ф. Достоевский", 2),
            Book("Мастер и Маргарита", "М. Булгаков", 4),
            Book("Евгений Онегин", "А. Пушкин", 1),
        ]
        self.orders = []

    def give_book(self, book, reader, return_date):
        if book.count == 0:
            return False
        book.count -= 1
        self.orders.append(Order(book, reader, return_date))
        return True

    def orders_to_remind(self):
        return [order for order in self.orders if order.needs_reminder()]


class MainWindow:
    def __init__(self, root):
        self.root = root
        self.library = Library()
        root.title("Учёт заказов книг")

        tk.Label(root, text="Доступные книги (двойной щелчок для заказа)").pack(pady=5)
        self.books_list = tk.Listbox(root, width=70, height=8)
        self.books_list.pack(padx=10)
        self.books_list.bind("<Double-Button-1>", self.open_order)

        tk.Label(root, text="Выданные книги").pack(pady=5)
        self.orders_list = tk.Listbox(root, width=70, height=8)
        self.orders_list.pack(padx=10)

        tk.Button(root, text="ПРОВЕРКА", command=self.check).pack(pady=5)
        tk.Button(root, text="Показать все", command=self.show_data).pack(pady=5)

        self.show_data()

    def show_books(self):
        self.books_list.delete(0, tk.END)
        for book in self.library.books:
            self.books_list.insert(tk.END, book.info())

    def show_orders(self, orders):
        self.orders_list.delete(0, tk.END)
        for order in orders:
            self.orders_list.insert(tk.END, order.info())

    def show_data(self):
        self.show_books()
        self.show_orders(self.library.orders)

    def check(self):
        orders = self.library.orders_to_remind()
        self.show_orders(orders)
        if not orders:
            messagebox.showinfo("Проверка", "Книг для напоминания нет")

    def open_order(self, event):
        selected = self.books_list.curselection()
        if not selected:
            return
        book = self.library.books[selected[0]]
        if book.count == 0:
            messagebox.showwarning("Нет в наличии", "Все экземпляры выданы")
            return
        OrderWindow(self, book)


class OrderWindow:
    def __init__(self, main, book):
        self.main = main
        self.book = book

        self.window = tk.Toplevel(main.root)
        self.window.title("Заказ книги")
        self.window.grab_set()

        tk.Label(self.window, text=f"{book.title}, {book.author}").pack(padx=20, pady=10)

        tk.Label(self.window, text="Имя читателя").pack()
        self.name_entry = tk.Entry(self.window, width=30)
        self.name_entry.pack(pady=5)

        tk.Label(self.window, text="Дата возврата (дд.мм.гггг)").pack()
        self.date_entry = tk.Entry(self.window, width=30)
        self.date_entry.pack(pady=5)

        tk.Button(self.window, text="Подтвердить", command=self.confirm).pack(pady=10)

    def confirm(self):
        reader = self.name_entry.get().strip()
        if not reader:
            messagebox.showerror("Ошибка", "Введите имя читателя", parent=self.window)
            return
        try:
            return_date = datetime.strptime(self.date_entry.get().strip(), "%d.%m.%Y").date()
        except ValueError:
            messagebox.showerror("Ошибка", "Введите дату в формате дд.мм.гггг", parent=self.window)
            return
        if return_date < date.today():
            messagebox.showerror("Ошибка", "Дата возврата уже прошла", parent=self.window)
            return
        self.main.library.give_book(self.book, reader, return_date)
        self.main.show_data()
        self.window.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    MainWindow(root)
    root.mainloop()
