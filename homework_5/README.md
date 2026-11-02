# Домашнее задание №5. Рекурсии

[Задание на Stepik](https://stepik.org/lesson/2659720/step/1?unit=2699640) · [Форма сдачи](https://stepik.org/lesson/2659720/step/4?unit=2699640)

| Задача | Объяснение, сложность и пошаговый пример | Решение | Тесты |
| --- | --- | --- | --- |
| 1. Tracer | [Разбор](tracer/README.md) | [source_tracer.py](tracer/source_tracer.py) | [test_tracer.py](tracer/test_tracer.py) |
| 2. Permutations | [Разбор](permutations/README.md) | [source_permutations.py](permutations/source_permutations.py) | [test_permutations.py](permutations/test_permutations.py) |
| 3. AVL | [Разбор](AVL/README.md) | [source_avl.py](AVL/source_avl.py) | [test_avl.py](AVL/test_avl.py) |

Я реализовал декоратор для визуализации рекурсии, использовал его при
построении перестановок и реализовал AVL-дерево со вставкой, удалением
и поиском. Для каждой задачи привёл объяснение корректности, оценки
времени и памяти, пошаговый пример и тесты.

## Запуск

Нужен Python 3. Сторонние библиотеки не используются.
Все команды выполняю из корня репозитория.

Все тесты домашнего задания:

```bash
python3 -B -m unittest discover -s homework_5 -t . -p 'test_*.py' -v
```

Демонстрации:

```bash
python3 -B -m homework_5.tracer.source_tracer
python3 -B -m homework_5.permutations.source_permutations
python3 -B -m homework_5.AVL.source_avl
```
