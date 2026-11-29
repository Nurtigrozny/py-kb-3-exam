last_id = 0
--- Коммит 1: создание сеанса ---
def add_session(sessions, movies, halls):
    global last_id
    if not movies or not halls:
        print("Сначала добавьте фильмы и залы")
        return
print("Фильмы:")
for movie in movies:
    print(movie["id"], movie["title"])
print("Залы:")
for hall in halls:
    print(hall["id"], hall["name"])

# --- Коммит 2: проверки ---
movie_text = input("ID фильма: ").strip()
hall_text = input("ID зала: ").strip()
if not movie_text.isdigit() or not hall_text.isdigit():
    print("ID должен быть числом")
    return
movie_id = int(movie_text)
hall_id = int(hall_text)
if not any(m["id"] == movie_id for m in movies):
    print("Фильм не найден")
    return
if not any(h["id"] == hall_id for h in halls):
    print("Зал не найден")
    return

date = input("Дата (например 2026-12-01): ").strip()
time = input("Время (например 18:30): ").strip()
if date == "" or time == "":
    print("Дата и время не могут быть пустыми")
    return

last_id += 1
sessions.append({"id": last_id, "movie_id": movie_id, "hall_id": hall_id,
                 "date": date, "time": time})
print("Сеанс добавлен, ID:", last_id)
--- Коммит 3: расписание ---
def show_sessions(sessions, movies, halls):
    if not sessions:
        print("Список сеансов пуст")
        return
    for s in sessions:
        movie_title = "Фильм удалён"
        for m in movies:
            if m["id"] == s["movie_id"]:
                movie_title = m["title"]
        hall_name = "Зал не найден"
        for h in halls:
            if h["id"] == s["hall_id"]:
                hall_name = h["name"]
        print(s["id"], movie_title, hall_name, s["date"], s["time"])
