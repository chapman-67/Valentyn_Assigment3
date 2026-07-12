book_profile = {
    "title": "Основи програмування",
    "author": "Іван Петренко",
    "year": 2023,
    "publisher_info": {
        "name": "Наукова думка",
        "city": "Київ",
    }
}
title = book_profile["title"]
author = book_profile["author"]
print("Назва книги:", title)
print("Автор:", author)

publisher_name = book_profile["publisher_info"]["name"]
city = book_profile["publisher_info"]["city"]
print("Видавництво:", publisher_name)
print(f'Книга "{title}" автора {author} була видана у місті {city}.')

if "year" in book_profile:
    print("Рік видання:", book_profile["year"])
else:
    print("Рік видання невідомий")

#Творче доповнення
book_profile["genre"] = "Навчальна література"
book_profile["pages"] = "320"
book_profile["available"] = True

print("Жанр:", book_profile.get("genre", "не вказано"))
print("Мова оригіналу:", book_profile.get("language", "не вказано"))

if book_profile["available"]:
    print(f'Книгу "{title}" можна взяти в бібліотеці.')
else:
    print(f'Книги "{title}" зараз немає в наявності.')