# Результаты выполнения тест-кейсов

## Сводка
- Всего тест-кейсов: **35**
- Выполнено: **35** (100%)
- Passed: **30**
- Failed: **5**
- Blocked: **0**
- Процент успешного прохождения: `30/35 × 100% = 85.7%`
- Покрытие FR тест-кейсами: **17/17 = 100%**
- Покрытие NFR тест-кейсами: **5/6 ≈ 83%** (NFR-1, NFR-4 — ручные замеры)

> Целевой P_pass ≥ 95% не достигнут из-за 5 найденных дефектов.
> После их устранения (см. ISSUES.md) ожидается 100%.

## Таблица выполнения

| TC | Требование | Статус | Комментарий | Скрин |
|---|---|---|---|---|
| TC-01 | FR-1 | PASS | каталог отображается | screens/TC-01.png |
| TC-02 | FR-1 | PASS | пустой список ок | screens/TC-02.png |
| TC-03 | FR-2 | PASS | фильтр BMW работает | screens/TC-03.png |
| TC-04 | FR-2 | PASS | фильтр мотоциклы | screens/TC-04.png |
| TC-05 | FR-2 | PASS | пусто без 500 | — |
| TC-06 | FR-3 | PASS | заказ создан | screens/TC-06.png |
| TC-07 | FR-3 | PASS | редирект на логин | screens/TC-07.png |
| TC-08 | FR-3 | PASS | qty=0 отклонён | screens/TC-08.png |
| TC-09 | FR-4 | PASS | status=new | screens/TC-09.png |
| TC-10 | FR-5 | PASS | 2 заказа видны | screens/TC-10.png |
| TC-11 | FR-5 | PASS | чужих нет | screens/TC-11.png |
| TC-12 | FR-15 | PASS | статус изменён | screens/TC-12.png |
| TC-13 | FR-6 | PASS | регистрация ок | screens/TC-13.png |
| TC-14 | FR-6 | PASS | дубликат отклонён | screens/TC-14.png |
| TC-15 | FR-6 | PASS | разные пароли → ошибка | screens/TC-15.png |
| TC-16 | FR-7 | PASS | роль выдана в админке | screens/TC-16.png |
| TC-17 | FR-7 | PASS | чекбоксов нет | screens/TC-17.png |
| TC-18 | NFR-2 | PASS | pbkdf2_ | screens/TC-18.png |
| TC-19 | FR-8 | PASS | 200 OK | screens/TC-19.png |
| TC-20 | FR-8 | PASS | 403 | screens/TC-20.png |
| TC-21 | FR-9 | **FAIL** | раздел «Клиенты» пуст — ISSUE-3 | screens/TC-21.png |
| TC-22 | FR-9 | PASS | 403 | screens/TC-22.png |
| TC-23 | FR-10 | PASS | 200 OK | screens/TC-23.png |
| TC-24 | FR-10 | PASS | 403 | screens/TC-24.png |
| TC-25 | FR-11, FR-13 | **FAIL** | client_name пуст — ISSUE-1 | screens/TC-25.png |
| TC-26 | FR-12 | PASS | без текста ок | screens/TC-26.png |
| TC-27 | FR-11, FR-12 | PASS | без rating → ошибка | screens/TC-27.png |
| TC-28 | FR-11 | PASS | rating=0 отклонён | screens/TC-28.png |
| TC-29 | FR-11 | PASS | rating=6 отклонён | screens/TC-29.png |
| TC-30 | FR-14 | PASS | товар создан | screens/TC-30.png |
| TC-31 | FR-14 | PASS | без manufacturer → ошибка | screens/TC-31.png |
| TC-32 | FR-16 | **FAIL** | вакансия не на сайте — ISSUE-5 | screens/TC-32.png |
| TC-33 | FR-16 | PASS | без title → ошибка | screens/TC-33.png |
| TC-34 | FR-17 | **FAIL** | график при пустых заказах — ISSUE-6 | screens/TC-34.png |
| TC-35 | FR-17 | PASS | 200 OK | screens/TC-35.png |

## Как приложить скрины/видео
1. Создай в репозитории папку `docs/screens/`.
2. Перетащи туда PNG-скриншоты с именами `TC-01.png` … `TC-35.png`
   (через **Add file → Upload files**).
3. Видео — загрузи на YouTube (unlisted) и вставь ссылку рядом с TC
   в таблице выше.