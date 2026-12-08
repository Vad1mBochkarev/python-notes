




# python manage.py makemigrations 


# ice_cream/migrations/0001_initial.py
from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):

    initial = True

    dependencies = [
    ]

    operations = [
        migrations.CreateModel(
            name='Category',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('is_published', models.BooleanField(default=True)),
                ('title', models.CharField(max_length=256)),
                ('slug', models.SlugField(max_length=64, unique=True)),
                ('output_order', models.PositiveSmallIntegerField(default=100)),
            ],
            options={
                'abstract': False,
            },
        ),
        migrations.CreateModel(
            name='Topping',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('is_published', models.BooleanField(default=True)),
                ('title', models.CharField(max_length=256)),
                ('slug', models.SlugField(max_length=64, unique=True)),
            ],
            options={
                'abstract': False,
            },
        ),
        migrations.CreateModel(
            name='Wrapper',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('is_published', models.BooleanField(default=True)),
                ('title', models.CharField(max_length=256)),
            ],
            options={
                'abstract': False,
            },
        ),
        migrations.CreateModel(
            name='IceCream',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('is_published', models.BooleanField(default=True)),
                ('title', models.CharField(max_length=256)),
                ('description', models.TextField()),
                ('is_on_main', models.BooleanField(default=False)),
                ('category', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='ice_creams', to='ice_cream.category')),
                ('toppings', models.ManyToManyField(to='ice_cream.Topping')),
                ('wrapper', models.OneToOneField(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='ice_cream', to='ice_cream.wrapper')),
            ],
            options={
                'abstract': False,
            },
        ),
    ] 








# Файл миграций — это инструкция для составления SQL-запроса.
# Увидеть запрос, который будет создан, можно с помощью команды

python manage.py sqlmigrate ice_cream 0001  

# где ice_cream — имя приложения, а 0001 — это номер миграции.






# python manage.py migrate 

# Отметка OK означает, что очередная операция успешно завершена. 
# Будет создано и несколько таблиц для встроенных приложений Django: auth, admin, sessions, contenttypes.
# Начальные миграции для этих таблиц встроены в соответствующие приложения, и Django оставалось только применить их. 







# django shell

class Category(PublishedModel):
    title = models.CharField(max_length=256)
    slug = models.SlugField(max_length=64, unique=True)
    output_order = models.PositiveSmallIntegerField(default=100)
    ... 
# id: автоинкрементный первичный ключ типа BigAutoField (создан автоматически);
# is_published: тип Bool, значение по умолчанию — True (унаследован от абстрактной модели PublishedModel);
# title: тип CharField, максимальная длина строки — 256 символов;
# slug: тип SlugField, максимальная длина строки — 64 символа;
# output_order: тип PositiveSmallIntegerField, значение по умолчанию — 100.
# Создайте новую запись в таблице ice_cream_category в базе данных с помощью метода .create():

# Импортируем модель, с которой планируем работать.
>>> from ice_cream.models import Category

# Cоздаём объект, передаём значения атрибутов. 
# Поля со значениями по умолчанию не заполняем: пусть это сделает Django ORM.
# В поле id тоже не передаём значение.
>>> Category.objects.create(title='Категория, созданная через shell', slug='shell_category')

# По нажатию Enter этот код выполнится, и на основе значений, 
# переданных в метод create(), будет создана новая запись в БД.
# О чём и будет сообщено вот такой строкой.
<Category: Category object (1)> 
При вызове метода .create() будет отправлен такой запрос к базе данных:

INSERT INTO ice_cream_category(is_published, title, slug, output_order)
VALUES (1, 'Категория, созданная через shell', 'shell_category', 100); 
Создадим ещё одну запись в БД:

# Обращаемся к интерфейсу objects модели Category и вызываем метод .create():
>>> Category.objects.create(is_published=False,
                            title='Ещё одна категория, созданная через shell',
                            slug='one_more_shell_category',
                            output_order=9
    )
# Получаем подтверждение:
<Category: Category object (2)> 
# Готово, в БД создались записи