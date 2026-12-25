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
