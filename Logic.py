# logic.py

def calculate_insulin(carbs):
    """
    Розрахунок дози інсуліну: 1 одиниця на 4 г вуглеводів.
    Обробка нечислових значень і нуля.
    """
    try:
        carbs = float(carbs)

        if carbs == 0:
            return "ℹ️ Інсулін не потрібен"

        elif carbs < 0:
            return "❌ Значення не може бути від’ємним"

        else:
            dose = round(carbs / 4, 2)
            return f"Потрібно {dose} од."

    except ValueError:
        return "❌ Літери писати не можна"
