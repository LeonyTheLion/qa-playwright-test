from pages.car_card_page import CarCardPage

def test_car_estimate(page):
    car_page = CarCardPage(page)

    # Открытие карточки автомобиля
    car_page.open_car_card()

    # Открытие формы с оценкой, заполнение полей и нажатие на кнопку "Записаться на оценку"
    car_page.estimate_form("Леонид", "79222222222")

    # Проверка наличия сообщения об ошибке
    car_page.check_error_message()
