from tkinter import *
from PIL import Image, ImageTk
from Logic import calculate_insulin


# Створення головного вікна
root = Tk()
root.title("insulin metric")  # Встановлення заголовку вікна
root.geometry("1536x1024")  # Встановлення розміру вікна


# Завантаження зображення і шлях до нього
background_image = Image.open("insulin metric.png")
background_photo = ImageTk.PhotoImage(background_image)

# Додавання зображення як фону
background_label = Label(root, image=background_photo)
background_label.image = background_photo  # збереження посилання
background_label.place(relwidth=1, relheight=1)

# Поле для введення
entry = Entry(root, font=("Arial", 14), justify="center")
entry.place(relx=0.35, rely=0.3, relwidth=0.3)

# Кнопка для розрахунку
def on_calculate():
    user_input = entry.get()   #Отримає введене значення
    result = calculate_insulin(user_input)  #викликає функцію
    result_label.config(text=result)    #показує результат

calculate_button = Button(root, text="Розрахувати", font=("Arial", 14), command=on_calculate)
calculate_button.place(relx=0.35, rely=0.4, relwidth=0.3)


# Мітка для результату
result_label = Label(root, text="", font=("Arial", 16), bg="#e0f7fa", fg="black")
result_label.place(relx=0.35, rely=0.5, relwidth=0.3)


# Запуск головного циклу програми
root.mainloop()
