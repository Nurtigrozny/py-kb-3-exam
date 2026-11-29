last_id = 0


# --- Коммит 4: add_hall ---
def add_hall(halls):
    global last_id
    name = input("Название зала: ").strip()
    if name == "":
        print("Название не может быть пустым")
        return
    rows = input("Количество рядов: ").strip()
    if not rows.isdigit() or int(rows) <= 0:
        print("Нужно положительное число")
        return
    seats = input("Мест в ряду: ").strip()
    if not seats.isdigit() or int(seats) <= 0:
        print("Нужно положительное число")
        return
    last_id += 1
    halls.append({"id": last_id, "name": name, "rows": int(rows), "seats_per_row": int(seats)})
    print("Зал добавлен, ID:", last_id)


# --- Коммит 5: show_halls ---
def show_halls(halls):
    if not halls:
        print("Список залов пуст")
        return
    for hall in halls:
        capacity = hall["rows"] * hall["seats_per_row"]
        print(hall["id"], hall["name"], "рядов:", hall["rows"],
              "мест в ряду:", hall["seats_per_row"], "вместимость:", capacity)
