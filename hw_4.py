class Comment:
    def __init__(self, text, author):
        self.text = text
        self.author = author
        self.replies = []
        self.is_deleted = False

    # Додаємо відповідь до коментаря
    def add_reply(self, reply_comment):
        self.replies.append(reply_comment)

    # Видаляємо коментар:

    def remove_reply(self, reason="Цей коментар було видалено."):
        self.text = reason
        self.is_deleted = True

    # Рекурсивний вивід коментарів з відступами
    def display(self, indent=0):
        prefix = " " * indent
        print(f"{prefix}{self.author}: {self.text}")
        for reply in self.replies:
            reply.display(indent + 4)


root = Comment("Яка чудова книга!", "Бодя")

neg1 = Comment("Книга повне розчарування :(", "Андрій")

pos1 = Comment("Мені дуже сподобалась! Читала на одному диханні.", "Оля")

crit1 = Comment("Що саме в ній чудового?", "Марина")

root.add_reply(neg1)
root.add_reply(pos1)
root.add_reply(crit1)

neg1_1 = Comment("Не книжка, а перевели купу паперу ні нащо...", "Сергій")
neg1.add_reply(neg1_1)

bad_comment = Comment("Це взагалі *** і повна дурня!", "Хтось")
neg1.add_reply(bad_comment)

bad_comment.remove_reply("Коментар видалено за використання ненормативної лексики.")

pos1_1 = Comment("Погоджуюсь! Особливо сподобався фінал.", "Ірина")
pos1.add_reply(pos1_1)

# --- Негативна відповідь на критичний коментар ---
crit1_1 = Comment("Та нічого! Просто хайп і реклама.", "Дмитро")
crit1.add_reply(crit1_1)

# --- Виводимо всю структуру ---
root.display()
