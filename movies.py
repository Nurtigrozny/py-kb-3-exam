last_id = 0


def add_movie(movies):
    global last_id
    title = input("Название фильма: ").strip()
    if title == "":
        print("Название не может быть пустым")
        return
    genre = input("Жанр: ").strip()
    if genre == "":
        print("Жанр не может быть пустым")
        return
    text = input("Длительность (мин): ").strip()
    if not text.isdigit() or int(text) <= 0:
        print("Длительность должна быть числом больше 0")
        return
    last_id += 1
    movies.append({
        "id": last_id,
        "title": title,
        "genre": genre,
        "duration": int(text),
    })
    print("Фильм добавлен, ID:", last_id)


def show_movies(movies):
    if not movies:
        print("Список фильмов пуст")
        return
    for movie in movies:
        print(movie["id"], "|", movie["title"], "|", movie["genre"], "|", movie["duration"], "мин")