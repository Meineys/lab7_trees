class Node:
    def __init__(self, text, yes=None, no=None):
        self.text = text
        self.yes = yes
        self.no = no

    def is_leaf(self):
        return self.yes is None and self.no is None


def ask_yes_no(prompt):
    while True:
        answer = input(prompt + " (да/нет): ").strip().lower()
        if answer in ["да", "д", "yes", "y"]:
            return True
        if answer in ["нет", "н", "no", "n"]:
            return False
        print("Пожалуйста, введите «да» или «нет».")


def build_initial_tree():
    return Node(
        "Это млекопитающее?",
        yes=Node(
            "Оно лает?",
            yes=Node("Собака"),
            no=Node("Кошка"),
        ),
        no=Node(
            "Оно покрыто чешуей?",
            yes=Node(
                "Оно дышит в воде?",
                yes=Node("Рыба"),
                no=Node("Змея"),
            ),
            no=Node("Птица"),
        ),
    )


def play_round(root):
    current = root
    while not current.is_leaf():
        if ask_yes_no(current.text):
            current = current.yes
        else:
            current = current.no

    if ask_yes_no(f"Это {current.text.lower()}?"):
        print("Ура! Я угадал!")
    else:
        old_animal = current.text
        new_animal = input("Какое животное вы загадали? ").strip()
        question = input(f"Какой вопрос поможет отличить «{old_animal}» от «{new_animal}»? ").strip()
        if not question.endswith("?"):
            question += "?"
        answer_for_new = ask_yes_no(f"Для «{new_animal}» ответ утвердительный?")

        current.text = question
        if answer_for_new:
            current.yes = Node(new_animal)
            current.no = Node(old_animal)
        else:
            current.yes = Node(old_animal)
            current.no = Node(new_animal)
        print("Спасибо! Я запомнил новое животное.")


tree = build_initial_tree()
print("Игра «Животные». Загадайте животное!")

while True:
    print()
    play_round(tree)
    if not ask_yes_no("Сыграем ещё раз?"):
        print("До встречи!")
        break
