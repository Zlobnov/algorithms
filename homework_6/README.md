# Домашнее задание №6. Сортировки

[Задание и форма сдачи на Stepik](https://stepik.org/lesson/2703145/step/1?unit=2742953)

| Задача | Объяснение и пошаговый пример | Решение | Тесты |
| --- | --- | --- | --- |
| Compare | [Разбор](compare/README.md) | [source_compare.py](compare/source_compare.py), [замеры](compare/benchmark.py) | [test_compare.py](compare/test_compare.py) |
| Iterative | [Разбор](iterative/README.md) | [source_iterative.py](iterative/source_iterative.py) | [test_iterative.py](iterative/test_iterative.py) |
| K-th | [Разбор](kth/README.md) | [source_kth.py](kth/source_kth.py) | [test_kth.py](kth/test_kth.py) |

Реализовал рекурсивные и итеративные merge sort и quicksort, сравнил время
работы рекурсивных версий. Для поиска k-го по величине элемента использовал
quickselect: массив целиком не сортируется, кучи не используются.

Все функции сохраняют исходный список. Сортировки возвращают новый список,
`kth_largest` — найденное значение. Повторы учитываются: например, второй
по величине элемент `[5, 5, 1]` равен `5`.

## Запуск

Нужен Python 3, сторонние библиотеки не используются.
Команды выполняются из корня репозитория.

```bash
python3 -B -m unittest discover -s homework_6 -t . -p 'test_*.py' -v
python3 -B -m homework_6.compare.benchmark
```

Для каждой задачи в разборе приведены идея, обоснование корректности,
оценки времени и памяти и пошаговый пример. Тесты проверяют примеры,
граничные случаи и воспроизводимые случайные массивы. Встроенная
`sorted` используется только как эталон в тестах и при проверке замеров.
