last_id = 0
--- Коммит 1: бронирование ---
def add_booking(bookings, sessions, halls):
    global last_id
    if not sessions:
        print("Нет сеансов")
        return
for s in sessions:
    print(s["id"], "зал", s["hall_id"], s["date"], s["time"])
text = input("ID сеанса: ").strip()
if not text.isdigit():
    print("Нужно число")
    return
session = None
for s in sessions:
    if s["id"] == int(text):
        session = s
if session is None:
    print("Сеанс не найден")
    return

name = input("Имя клиента: ").strip()
if name == "":
    print("Имя не может быть пустым")
    return

hall = None
for h in halls:
    if h["id"] == session["hall_id"]:
        hall = h
if hall is None:
    print("Зал не найден")
    return

row_text = input("Ряд: ").strip()
seat_text = input("Место: ").strip()
if not row_text.isdigit() or not seat_text.isdigit():
    print("Нужны числа")
    return
row = int(row_text)
seat = int(seat_text)
if row < 1 or row > hall["rows"] or seat < 1 or seat > hall["seats_per_row"]:
    print("Такого места нет в зале")
    return

for b in bookings:
    if b["session_id"] == session["id"] and b["row"] == row and b["seat"] == seat:
        print("Место уже занято")
        return

last_id += 1
bookings.append({"id": last_id, "session_id": session["id"],
                 "customer_name": name, "row": row, "seat": seat})
print("Бронь создана, ID:", last_id)
--- Коммит 2: вывод ---
def show_bookings(bookings, sessions):
    if not bookings:
        print("Список броней пуст")
        return
    for b in bookings:
        when = "сеанс не найден"
        for s in sessions:
            if s["id"] == b["session_id"]:
                when = s["date"] + " " + s["time"]
        print(b["id"], b["customer_name"], "ряд", b["row"], "место", b["seat"], when)
--- Коммит 3: отмена ---
def cancel_booking(bookings):
    text = input("ID брони для отмены: ").strip()
    if not text.isdigit():
        print("Нужно число")
        return
    booking_id = int(text)
    for b in bookings:
        if b["id"] == booking_id:
            bookings.remove(b)
            print("Бронь отменена")
            return
    print("Бронь не найдена")
