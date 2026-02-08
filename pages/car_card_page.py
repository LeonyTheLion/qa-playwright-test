from playwright.sync_api import Page, expect

class CarCardPage:
    def __init__(self, page: Page):
        self.page = page
        self.dialog = page.get_by_role("dialog").filter(has_text="Хотите получить точную оценку?")

        # Кнопка "Оцените ваш автомобиль"
        self.rate_button = page.get_by_role("button", name="Оцените ваш автомобиль")

        # Кнопка "Записаться на оценку"
        self.estimate_button = page.get_by_role("button", name="Записаться на оценку")

        # Поле "Представьтесь"
        self.name_input = self.dialog.locator('[formcontrolname="name"]')

        # Поле "Телефон"
        self.phone_input = self.dialog.locator('[formcontrolname="phone"] input')

        # Кнопка "Записаться на оценку"
        self.submit_button = self.dialog.locator('button[type="submit"]')

        # Элемент с ошибкой при нажатии на кнопку "Записаться на оценку"
        self.error_message = self.dialog.locator("span.tr-error-message")


    # Открытие карточки авто
    def open_car_card(self):
        self.page.goto(
            'https://m53.ru/buy-cars/used/lada/vesta-2015/u3175396',
            wait_until="domcontentloaded")

    # Открытие формы и нажатие на кнопку "Записаться"
    def estimate_form(self, name, phone):
        self.rate_button.click()
        self.estimate_button.click()
        self.name_input.fill(name)
        self.phone_input.fill(phone)
        self.submit_button.click()

    # Проверка, что появляется сообщение об ошибке при нажатии на кнопку "Записаться на оценку"
    def check_error_message(self):
        expect(self.error_message).to_be_visible()
        expect(self.error_message).to_have_text(
            "Пожалуйста, примите соглашение на обработку для отправки данных."
        )