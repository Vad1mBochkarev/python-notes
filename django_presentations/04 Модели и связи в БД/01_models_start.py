# Модели наследуются от класса Model из модуля models. 

# cinema/models.py
# Импортируем модуль с классом Model, от которого будем наследовать модели:
from django.db import models


class VideoProduct(models.Model):
    title = models.CharField(max_length=128)
    


CREATE TABLE "cinema_videoproduct" (
  "id" integer NOT NULL PRIMARY KEY AUTOINCREMENT,
  "title" varchar(128) NOT NULL
); 




# ЗАДАНИЕ 1
# Ваша задача — подружить проект с базой данных.

# В файле models.py приложения ice_cream создайте три модели:
# Wrapper (обёртки и упаковки мороженого)
#   - title — строка (не более 256 символов);
#   - is_published — булев тип (по умолчанию — True).
# Topping (топпинги — добавки для мороженого)
#   - title — строка (не более 256 символов);
#   - slug — поле типа slug (не более 64 символов, уникальное в пределах таблицы).
#   - is_published — булев тип (по умолчанию — True);
# IceCream (сорта мороженого)
#   - title — строка (не более 256 символов);
#   - description — текстовое поле.
#   - is_on_main — булев тип (по умолчанию — False);
#   - is_published — булев тип (по умолчанию — True);
# Поле is_published будет определять, должна ли запись публиковаться на сайте или надо скрыть её от посетителей.
# Поле is_on_main указывает, должна ли запись выводиться на главную страницу проекта. 




# ЗАДАНИЕ 2
# В файле models.py приложения ice_cream создайте модель Category (категории сортов мороженого).

# Поля модели:
#   - title — строка (не более 256 символов)
#   - slug — поле типа slug (не более 64 символов, уникальное в пределах таблицы)
#   - output_order — целочисленное поле с ограничением значений от 0 до 32767 (значение по умолчанию — 100)
#   - is_published — булев тип (по умолчанию — True)

# Поле output_order — это «вес» записи, определяющий порядок её отображения на странице проекта;
# в дальнейшем с помощью этого поля, используя ORDER BY,
# администратор сможет менять порядок вывода данных на веб-страницу:
# чем меньше «вес» записи — тем выше она отобразится («лёгкое — всплывает»).

# Подсказка: Для целочисленного поля с диапазоном значений есть специальный тип данных.








# # cinema/models.py
from django.db import models

class OriginalTitle(models.Model):
    title = models.CharField(max_length=128)

class VideoProduct(models.Model):
    title = models.CharField(max_length=128)
    # Описываем поле, ссылающееся на модель OriginalTitle:
    original_title = models.OneToOneField(
        # На какую модель ссылаемся
        OriginalTitle,
        # Поведение при удалении:
        # если оригинальное имя будет удалено,
        # то и сам фильм будет удалён. 
        on_delete=models.CASCADE
    ) 








# Ссылающуюся модель можно описать выше той, на которую она ссылается.
# В этом случае имя модели, на которую ведёт ссылка, нужно указать в кавычках:

# cinema/models.py
from django.db import models

class VideoProduct(models.Model):
    title = models.CharField(max_length=128)
    original_title = models.OneToOneField(
        'OriginalTitle',  # Имя связанной модели заключаем в кавычки.
        on_delete=models.CASCADE
    )

# Модель OriginalTitle описана позже, чем VideoProduct.
class OriginalTitle(models.Model):
    title = models.CharField(max_length=128) 




# При миграции Django ORM создаст такие запросы:

CREATE TABLE "cinema_originaltitle" 
("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT,
"title" varchar(128) NOT NULL
);

CREATE TABLE "cinema_videoproduct" 
("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, 
"title" varchar(128) NOT NULL, 
"original_title_id" bigint NOT NULL UNIQUE REFERENCES "cinema_originaltitle" ("id")
); 






class VideoProduct(models.Model):
    ...
    original_title = models.OneToOneField(
        OriginalTitle,  
        on_delete=models.SET_NULL,
        null=True
    ) 




# Связь Многие ко многим
# 1 вариант
from django.db import models

class VideoProduct(models.Model):
    title = models.CharField(max_length=128)

class Director(models.Model):
    full_name = models.CharField(max_length=128)

class DirectorVideoProduct(models.Model):
    video_product = models.ForeignKey(VideoProduct, on_delete=models.CASCADE)
    director = models.ForeignKey(Director, on_delete=models.CASCADE) 



# 2 вариант
from django.db import models

class Director(models.Model):
    full_name = models.CharField(max_length=128)

class VideoProduct(models.Model):
    title = models.CharField(max_length=128)
    directors = models.ManyToManyField(Director) 




CREATE TABLE "cinema_director" 
("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT,
 "full_name" varchar(128) NOT NULL
);

CREATE TABLE "cinema_videoproduct" 
("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT,
 "title" varchar(128) NOT NULL
);

CREATE TABLE "cinema_videoproduct_director" 
("id" integer NOT NULL PRIMARY KEY AUTOINCREMENT, 
"videoproduct_id" bigint NOT NULL REFERENCES "cinema_videoproduct" ("id"),
"director_id" bigint NOT NULL REFERENCES "cinema_director" ("id")
);
CREATE UNIQUE INDEX 
"cinema_videoproduct_director_videoproduct_id_director_id_009e8ea6_uniq" 
    ON "cinema_videoproduct_director" ("videoproduct_id", "director_id");
CREATE INDEX "cinema_videoproduct_director_videoproduct_id_805e209b" 
    ON "cinema_videoproduct_director" ("videoproduct_id");
CREATE INDEX "cinema_videoproduct_director_director_id_2356c5d4" 
    ON "cinema_videoproduct_director" ("director_id"); 




















from django.db import models

class Director(models.Model):
    full_name = models.CharField(max_length=128)

class VideoProduct(models.Model):
    title = models.CharField(max_length=128)
    # Параметр through указывает, какую модель надо назначить промежуточной:
    directors = models.ManyToManyField(Director, through='Partnership')

class Partnership(models.Model):
    # Поле, ссылающееся на модель Director:
    director = models.ForeignKey(Director, on_delete=models.CASCADE)
    # Поле, ссылающееся на модель VideoProduct:
    videoproduct = models.ForeignKey(VideoProduct, on_delete=models.CASCADE)
    # Дополнительные поля:
    # дата начала работы режиссёра над фильмом...
    date_joined = models.DateField()
    # ...и история о том, почему на фильм пригласили именно этого режиссёра.
    invite_reason = models.CharField(max_length=300) 







# Вот пример использования related_name:

from django.db import models

class Author(models.Model):
    name = models.CharField(max_length=100)

class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.ForeignKey(Author, on_delete=models.CASCADE, related_name='books')

# В этом примере, у модели Book есть поле author, связанное с моделью Author через ForeignKey.
# Параметр related_name='books' указывает, что для доступа ко всем книгам автора,
# связанным с объектом модели Author, можно использовать атрибут books. Например вот так:
author = Author.objects.get(name='Александр Пушкин')
pushkin_books = author.books.all()


# Если не указывать related_name, то для доступа к связанным книгам пришлось бы использовать имя book_set.
# Такое имя генерируется автоматически добавлением постфикса «_set» к имени модели.
pushkin_books = author.book_set.all()





# ЗАДАНИЕ 3
# В файле models.py приложения ice_cream описаны четыре модели: 
# Category — категории сортов мороженого; каждое мороженое принадлежит лишь одной категории; одной категории может принадлежать несколько сортов;
# Topping — добавки к мороженому; к каждому мороженому может прилагаться несколько топпингов;
# Wrapper — обёртки для мороженого; у каждого сорта мороженого может быть только одна обёртка;
# IceCream — сорта мороженого.

# В модель IceCream добавьте поля, связывающие её с остальными моделями:
#  С моделью Category:
#    - имя поля: category;
#    - тип связи: N:1;
#    - обязательное поле;
#    - при удалении категории должны быть удалены все сорта мороженого из этой категории
#  С моделью Topping:
#    - имя поля: toppings;
#    - тип связи: N:M;
#    - обязательное поле;
#  С моделью Wrapper:
#    - имя поля: wrapper;
#    - тип связи: 1:1;
#    - необязательное поле;
#    - при удалении связанной записи в этом поле должно быть установлено NULL.

# (Для создания связи N:M используйте поле models.ManyToManyField().)
# Используйте код из прошлых заданий, либо обновите следующим:
from django.db import models


# Категории.
class Category(models.Model):
    is_published = models.BooleanField(default=True)
    title = models.CharField(max_length=256)
    slug = models.SlugField(max_length=64, unique=True)
    output_order = models.PositiveSmallIntegerField(default=100)


# Топпинги.
class Topping(models.Model):
    is_published = models.BooleanField(default=True)
    title = models.CharField(max_length=256)
    slug = models.SlugField(max_length=64, unique=True)


# Обёртки.
class Wrapper(models.Model):
    is_published = models.BooleanField(default=True)
    title = models.CharField(max_length=256)


# Сорта мороженого.
class IceCream(models.Model):
    is_published = models.BooleanField(default=True)
    is_on_main = models.BooleanField(default=False)
    title = models.CharField(max_length=256)
    description = models.TextField()
    # Создайте нужные связи между моделями:
    wrapper = ...
    category = ...
    toppings = ...




# ЗАДАНИЕ 4
# Создайте новое приложение в проекте - core. Оно должно включать в себя только три файла: __init__.py, apps.py и models.py.
# (остальные файлы можно удалить)
# Зарегистрируйте приложение в проекте.

# В файле models.py приложения core создайте абстрактную модель PublishedModel.
# Эта модель должна добавлять в модели-наследники флаг is_published со значением по умолчанию True.

# Импортируйте модель PublishedModel в файл models.py приложения ice_cream и проведите рефакторинг кода:
# уберите из моделей Category, Topping, Wrapper и IceCream повторяющиеся поля
# и примените наследование от абстрактной модели.
