# Django + Stripe Shop

Backend-приложение интернет-магазина на Django с интеграцией Stripe Checkout.

Проект позволяет создавать товары и заказы через Django Admin, формировать Stripe Checkout Session для оплаты одного товара или заказа, применять скидки и налоги, а также поддерживает оплату в разных валютах.

## Стек

* Python 3.14
* Django 6.1
* PostgreSQL 16
* Stripe API
* Docker
* Docker Compose
* Gunicorn
* HTML / JavaScript
* Django Admin

## Реализованный функционал

### Товары

Модель `Item` содержит:

* название;
* описание;
* цену;
* валюту.

Для каждого товара можно создать отдельную страницу с информацией о товаре и кнопкой оплаты.

### Оплата товара

Endpoint:

```text
/buy/<id>
```

Создаёт Stripe Checkout Session для выбранного товара и возвращает `session_id`.

После получения `session_id` JavaScript перенаправляет пользователя на Stripe Checkout.

### Заказы

Модель `Order` позволяет объединить несколько товаров.

Каждая позиция заказа (`OrderItem`) содержит:

* товар;
* количество.

Для заказа автоматически рассчитывается общая стоимость с учётом количества товаров.

Endpoint:

```text
/order/<id>
```

отображает содержимое заказа.

Оплата заказа:

```text
/buy-order/<id>
```

При создании Stripe Checkout Session все позиции заказа передаются в `line_items`.

### Скидки

Для заказа можно указать скидку в процентах.

При создании платежа приложение создаёт Stripe Coupon и передаёт его в Checkout Session.

Скидка также учитывается при расчёте общей стоимости заказа.

### Налоги

Для заказа можно указать налог в процентах.

При создании платежа создаётся Stripe Tax Rate, который применяется к позициям заказа и отображается в Stripe Checkout.

### Разные валюты

Для `Item` предусмотрено поле `currency`.

В зависимости от валюты товара при создании Stripe Checkout используется соответствующая валюта.

Поддерживаются:

* RUB;
* USD.

### Django Admin

Через административную панель можно управлять:

* товарами;
* заказами;
* позициями заказа;
* скидками;
* налогами;
* пользователями.

Позиции заказа, скидка и налог отображаются непосредственно внутри страницы соответствующего заказа.

## URL

Основные endpoints приложения:

```text
/item/<id>          Страница товара
/buy/<id>           Создание Stripe Checkout Session для товара
/order/<id>         Страница заказа
/buy-order/<id>     Создание Stripe Checkout Session для заказа
/success/           Страница успешной оплаты
/cancel/            Страница отменённой оплаты
/admin/             Django Admin
```

## Переменные окружения

Приложение использует переменные окружения для конфигурации Django, PostgreSQL и Stripe.

Пример `.env`:

```env
STRIPE_PUBLISHABLE_KEY=
STRIPE_SECRET_KEY=

DJANGO_SECRET_KEY=
DEBUG=False

POSTGRES_DB=
POSTGRES_USER=
POSTGRES_PASSWORD=
POSTGRES_HOST=db
POSTGRES_PORT=5432
```

Секретные ключи Stripe и `DJANGO_SECRET_KEY` не должны добавляться в Git.

Для оплаты используются Stripe API keys из **Test Mode**.

## Запуск через Docker

### 1. Клонирование репозитория

```bash
git clone <URL_REPOSITORY>
cd <PROJECT_DIRECTORY>
```

### 2. Создание `.env`

Создайте файл `.env` в корне проекта и заполните необходимые переменные:

```env
STRIPE_PUBLISHABLE_KEY=your_stripe_publishable_key
STRIPE_SECRET_KEY=your_stripe_secret_key

DJANGO_SECRET_KEY=your_django_secret_key
DEBUG=False

POSTGRES_DB=stripe_db
POSTGRES_USER=stripe_user
POSTGRES_PASSWORD=your_password

POSTGRES_HOST=db
POSTGRES_PORT=5432
```

### 3. Запуск

```bash
docker compose up --build
```

После запуска приложение будет доступно по адресу:

```text
http://localhost:8000/
```

Django автоматически:

1. применит миграции;
2. соберёт static-файлы;
3. запустит Gunicorn.

PostgreSQL работает в отдельном Docker-контейнере.

Данные PostgreSQL сохраняются в Docker volume:

```text
postgres_data
```

## Создание администратора

После запуска контейнеров выполните:

```bash
docker compose exec web python manage.py createsuperuser
```

После создания пользователя административная панель доступна по адресу:

```text
http://localhost:8000/admin/
```

## Проверка Stripe

Проект использует Stripe в тестовом режиме.

После создания товара или заказа через Django Admin можно открыть соответствующую страницу и перейти к оплате.

Stripe Checkout создаётся непосредственно через Python-библиотеку Stripe:

```python
stripe.checkout.Session.create(...)
```

Для проверки оплаты необходимо использовать тестовые данные Stripe.

## Docker

Проект содержит:

* `Dockerfile` для сборки Django-приложения;
* `docker-compose.yml` для запуска Django и PostgreSQL;
* отдельный PostgreSQL volume для сохранения данных;
* Gunicorn для запуска Django-приложения.

Приложение запускается внутри Docker-контейнера от отдельного пользователя, а не от `root`.

## Бонусные задачи

Реализованы следующие дополнительные задачи:

* [x] Docker
* [x] Environment variables
* [x] Django Admin
* [x] Модель `Order`
* [x] Модель `Discount`
* [x] Модель `Tax`
* [x] Поле `Item.currency`


## Структура проекта

```text
.
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── manage.py
├── .env
├── myproject/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── ...
└── shop/
    ├── admin.py
    ├── models.py
    ├── views.py
    ├── urls.py
    ├── migrations/
    └── templates/
        └── shop/
            ├── item.html
            ├── order.html
            ├── success.html
            └── cancel.html
```

## Примечание

Проект предназначен для демонстрации работы Django, PostgreSQL и Stripe API.

Платежи выполняются в тестовом режиме Stripe и не предназначены для проведения реальных платежей.
