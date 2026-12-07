# информационная система для компании "Тропа"

тех. стек: `python`, `django`, `sqlite`, `HTML+CSS`

вся информация о БД находится в папке `DB/`

код программы находится в папках `config/` и `shop/`,

зависимости - в файле `requirements.txt` с помощью
```commandline
pip freeze > requirements.txt
``` 

для запуска проекта выполнить установку зависимостей и запустить сервер:
```commandline
pip install -r requirements.txt
python manage.py runserver
```

пользователю с ролью "Администратор" или "Менеджер" доступен вход в админ-панель:
Логин: `admin`
Пароль: `admin`