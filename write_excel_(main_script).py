import xlsxwriter
from parser import all_find_data
def writer(book_data):
    book = xlsxwriter.Workbook('data.xlsx')
    page = book.add_worksheet('Книги')
    page.set_column('A:A', 30); page.write(0, 0, 'Название')
    page.set_column('B:B', 50); page.write(0, 1, 'Краткое описание')
    page.set_column('C:C', 40); page.write(0, 2, 'Ссылка на ст раницу')
    page.set_column('D:D', 40); page.write(0, 3, 'Ссылка на изображение')
    page.set_column('E:E', 10); page.write(0, 4, 'Цена')
    page.set_column('F:F', 10); page.write(0, 5, 'Налог')
    page.set_column('G:G', 30); page.write(0, 6, 'Доступность')
    page.set_column('H:H', 10); page.write(0, 7, 'Отзывы')
    row = 1
    for data in book_data():
        for col, item in enumerate(data):
            page.write(row, col, item)
        row += 1
    book.close()
writer(all_find_data)