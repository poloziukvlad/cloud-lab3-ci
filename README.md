# Lab 3 – Simple CI/CD with GitHub Actions

Маленький приклад застосунку на Python та налаштований пайплайн CI/CD.

## Опис

- `app.py` — містить функцію `add(a, b)`, яка повертає суму двох чисел.
- `test_app.py` — тести для функції `add`, реалізовані за допомогою `pytest`.
- `.github/workflows/ci.yml` — пайплайн GitHub Actions з двох послідовних кроків:
  1. запуск тестів;
  2. симуляція деплою (виводить у лог рядок `Deployed`).

## Локальний запуск

```bash
pip install -r requirements.txt
pytest
```


