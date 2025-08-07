# goit-algo2-hw-06

# MapReduce Word Frequency Analyzer

Цей проєкт реалізує аналіз частоти слів у тексті, завантаженому з інтернету, за допомогою парадигми **MapReduce** та Python-модуля `concurrent.futures` для паралельної обробки. Результати візуалізуються за допомогою бібліотеки `matplotlib`.

## Структура

- `mapreduce_wordcount.py` — основний скрипт
- `README.md` — інструкція щодо запуску та вимог

### Віртуальне середовище

python -m venv venv
source venv/Scripts/activate

### Залежності

pip install matplotlib requests

### Запуск

python mapreduce_wordcount.py

Програма:

Завантажує текст із URL (Гутенберг: Pride and Prejudice)

Паралельно обробляє текст, рахуючи слова

Виводить топ-10 найчастіше вживаних слів на графіку

### Приклад результату

Копировать
Редактировать
Завантаження тексту...
Розбиття тексту на шматки...
Виконання MapReduce...
Злиття результатів...
Візуалізація результатів...

### Результат

![alt text](img/01.jpg)

![alt text](img/02.jpg)
