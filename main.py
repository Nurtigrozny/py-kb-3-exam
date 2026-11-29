from movies import add_movie, show_movies, delete_movie
from halls import add_hall, show_halls
from sessions import add_session, show_sessions
from bookings import add_booking, show_bookings, cancel_booking

movies = []
halls = []
sessions = []
bookings = []


def show_menu():
    print("\n=== Cinema Management System ===")
    print("1. Добавить фильм")
    print("2. Показать фильмы")
    print("3. Удалить фильм")
    print("4. Добавить зал")
    print("5. Показать залы")
    print("6. Добавить сеанс")
    print("7. Показать сеансы")
    print("8. Забронировать место")
    print("9. Показать брони")
    print("10. Отменить бронь")
    print("0. Выход")


while True:
    show_menu()
    choice = input("Выберите действие: ").strip()
    if choice == "0":
        print("До свидания!")
        break
    elif choice == "1":
        add_movie(movies)
    elif choice == "2":
        show_movies(movies)
    elif choice == "3":
        delete_movie(movies)
    elif choice == "4":
        add_hall(halls)
    elif choice == "5":
        show_halls(halls)
    elif choice == "6":
        add_session(sessions, movies, halls)
    elif choice == "7":
        show_sessions(sessions, movies, halls)
    elif choice == "8":
        add_booking(bookings, sessions, halls)
    elif choice == "9":
        show_bookings(bookings, sessions)
    elif choice == "10":
        cancel_booking(bookings)
    else:
        print("Неверный пункт меню")
