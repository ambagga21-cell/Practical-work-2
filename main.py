import random
import time
import sys

def print_slow(text, delay=0.03):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def clear_screen():
    print("\n" * 50)

# === УРОВЕНЬ 1: РАСШИФРОВКА СИГНАЛА ===
def level1():
    print_slow("\n📻 УРОВЕНЬ 1: АВАРИЙНЫЙ ПУЛЬТ")
    print_slow("Ты находишь пульт с мигающим дисплеем: «СИГНАЛ ИСКАЖЁН».")
    print_slow("Чтобы запустить поезд, нужно восстановить частоту из шума.")
    
    code = [random.randint(1, 9) for _ in range(4)]
    attempts = 5  # ← 5 попыток!
    
    print_slow("\nПодсказка от системы:")
    print_slow("- Каждая цифра от 1 до 9")
    print_slow("- Правильная цифра на правильном месте: ✅")
    print_slow("- Правильная цифра, но не на своём месте: 🔄")
    print_slow("- Нет такой цифры: ❌")
    
    while attempts > 0:
        guess_input = input(f"\nВведите 4 цифры (попыток: {attempts}): ").strip()
        if len(guess_input) != 4 or not guess_input.isdigit():
            print("Введите ровно 4 цифры!")
            continue
        
        guess = [int(d) for d in guess_input]
        if guess == code:
            print_slow("✅✅✅✅")
            print_slow("СИГНАЛ ВОССТАНОВЛЕН! Поезд готов к отправке.")
            return True
        
        feedback = []
        for i in range(4):
            if guess[i] == code[i]:
                feedback.append("✅")
            elif guess[i] in code:
                feedback.append("🔄")
            else:
                feedback.append("❌")
        print(" ".join(feedback))
        attempts -= 1
    
    print_slow(f"\nСистема отключилась. Правильный код: {''.join(map(str, code))}")
    return False

# === УРОВЕНЬ 2: ЛОГИЧЕСКАЯ РАЗВИЛКА (НЕ РАНДОМ!) ===
def level2():
    print_slow("\n🛤️ УРОВЕНЬ 2: ТОННЕЛИ БЕЗ ВОЗВРАТА")
    print_slow("Поезд остановился у трёх тоннелей. Над каждым — надпись.")
    print_slow("Древний закон гласит: «Ровно ОДНА из этих надписей — ложь».")
    
    print_slow("\nНад тоннелем A: «Выход не в C»")
    print_slow("Над тоннелем B: «Выход в A или C»")
    print_slow("Над тоннелем C: «Выход не здесь»")
    
    print_slow("\nПодумай внимательно. Где выход?")
    
    choice = input("\nВыбери тоннель (A/B/C): ").strip().upper()
    
    # Логика решения:
    # — Если выход в B:
    #     A: «не в C» → правда (выход в B)
    #     B: «в A или C» → ложь (выход в B)
    #     C: «не здесь» → правда (выход не в C)
    # → Только одна ложь → ✅
    if choice == "B":
        print_slow("✨ Ты выбрал мудро! Тоннель ведёт к свету!")
        return True
    else:
        print_slow("💀 Стены сомкнулись. Это была ловушка...")
        return False

# === ФИНАЛ ===
def show_ending(success):
    if success:
        print_slow("\n🌅 ТЫ ВЫБРАЛСЯ!")
        print_slow("Поезд вырывается на поверхность — рассвет окрашивает небо.")
        print_slow("Ты — последний выживший. Но теперь у тебя есть шанс начать заново.")
    else:
        print_slow("\n🌑 Поезд исчезает в вечной тьме подземелья...")
        print_slow("Никто не узнает, что ты был так близок к свободе.")

# === ОСНОВНАЯ ИГРА ===
def main():
    clear_screen()
    print_slow("🚇 ПОСЛЕДНИЙ ПОЕЗД В НЕБЕСА 🌌")
    print_slow("Ты очнулся в вагоне метро. Вокруг — тишина и мрак.")
    print_slow("Единственный шанс на спасение — запустить аварийный поезд.")
    time.sleep(1.5)
    
    name = input("\nКак тебя зовут? ").strip() or "Пассажир"
    print_slow(f"\nУдачи, {name}. Ты — последняя надежда.")
    
    # Повторяем уровень 1, пока не пройдём
    while True:
        if level1():
            break
        else:
            show_ending(False)
            again = input("\nХочешь попробовать запустить поезд снова? (да/нет): ").strip().lower()
            if again in ("да", "y", "yes"):
                print_slow("\nТы возвращаешься к пульту...")
                time.sleep(0.8)
                continue
            else:
                print_slow("\nТы остаёшься в темноте... Поезд молчит навсегда.")
                return
    
    print_slow("\nДвигатель ревёт. Поезд трогается...")
    time.sleep(1)
    
    if level2():
        show_ending(True)
    else:
        show_ending(False)
    
    # Повтор всей игры
    print("\n" + "═" * 50)
    again = input("Начать новое приключение? (да/нет): ").strip().lower()
    if again in ("да", "y", "yes"):
        main()
    else:
        print_slow("\nМожет, в следующий раз... Прощай.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nТы вышел из поезда... Но он всё ещё ждёт.")
        sys.exit()