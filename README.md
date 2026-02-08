# Автотест на Python + Playwright

## Установка и запуск проекта
1. Клонировать репозиторий:
```bash
git clone <ссылка-на-ваш-репозиторий>
cd qa-playwright-test
```

## Зависимости 
2. Установить зависимости:

```bash
pip install -r requirements.txt
python -m playwright install
```

3. Запускаем тест:

```  bash
pytest -v
```

## Структура теста

Тест реализован с использованием паттерна Page Object Model (POM).

- `pages/car_card_page.py` — содержит локаторы и методы взаимодействия со страницей карточки автомобиля.
- `tests/test_consent_checkbox_is_required.py` — автотест, проверяющий обязательность чекбокса согласия.