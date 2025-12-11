import turtle

def koch_curve(length, level):
    if level == 0:
        turtle.forward(length)
    else:
        koch_curve(length / 3, level - 1)
        turtle.left(60)
        koch_curve(length / 3, level - 1)
        turtle.right(120)
        koch_curve(length / 3, level - 1)
        turtle.left(60)
        koch_curve(length / 3, level - 1)

def draw_koch_snowflake(size, level):
    # Налаштування вікна
    turtle.speed('fastest')
    turtle.bgcolor('#000FF0')  
    turtle.color('white')
    turtle.pensize(2)
    turtle.hideturtle()
    
    # Центруємо сніжинку
    turtle.penup()
    turtle.backward(size / 1.732)  # ≈ size / √3
    turtle.left(30)
    turtle.pendown()
    
    # Малюємо три сторони сніжинки
    for _ in range(3):
        koch_curve(size, level)
        turtle.right(120)
    
    # Завершуємо малювання
    turtle.done()

# Основна частина програми
if __name__ == "__main__":
    # Запитуємо рівень рекурсії у користувача
    try:
        level = int(input("Введіть рівень рекурсії (наприклад, 0, 1, 2, 3): "))
        if level < 0:
            print("Рівень рекурсії має бути не менше 0. Використовуємо 0.")
            level = 0
    except ValueError:
        print("Некоректне значення. Використовуємо рівень 2.")
        level = 2

    # Розмір сніжинки (можна теж запитувати, але для простоти зафіксуємо)
    size = 300

    # Малюємо сніжинку
    draw_koch_snowflake(size, level)