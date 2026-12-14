# Homework 1 
ФИО: Третьяков Иван Владимироович   
Группа:   402
## Выполненные задачи 
- Reverse Complement 
- Neighbors 
- Frequent Words with Mismatches and Reverse Complements
## Git commands
- `git status` — посмотреть состояние файлов
- `git diff` — посмотреть изменения
- `git add FILE` — подготовить файл к коммиту
- `git commit -m "MESSAGE"` — создать коммит
- `git push` — отправить коммиты на GitHub
- `git log --oneline` — посмотреть историю
- `git branch NAME` — создать ветку 
- `git switch NAME` — перейти в другую ветку 
- `git switch -c NAME` — создать ветку и перейти в неё 
- `git merge BRANCH` — выполнить слияние 
- `git revert -m 1 HASH` — отменить merge-коммит 
- `git revert HASH` — отменить обычный коммит 
- `git log --oneline --graph --all` — показать историю и ветвление 
- `git branch -d NAME` — удалить локальную ветку 
- `git push origin --delete NAME` — удалить удалённую ветку 


## Branching and revert 


### Последовательность команд

Ниже приведена последовательность git-команд, которая использовалась при работе с ветками `HW1` и `testing` и при отмене коммитов

```
git switch -c HW1

git add HW1/
git add HW1/README.md
git commit -m "Add HW1 README"
git push -u origin HW1

git add HW1/reverse_complement.py
git commit -m "Add reverse complement function"
git push

git branch testing

git add HW1/README.md
git commit -m "Add Git command reference"
git push

git switch testing
git add HW1/neighbors.py
git commit -m "Add neighborhood functions"
git push -u origin testing

git switch HW1
git merge --no-ff testing -m "Merge testing into HW1"
git push
git log --oneline --graph --all

git revert -m 1 2005fab
git push

git switch testing
git add HW1/frequent_kmers.py
git commit -m "Add frequent k-mer search"
git push

git switch HW1
git merge --no-ff testing -m "Merge updated testing into HW1"
git push
git log --oneline --graph --all

git revert 62aa3b9
git push

git add HW1/README.md
git commit -m "Describe branching and revert"
git push

git branch -d testing
git push origin --delete testing

git switch main
git pull
```

### Отменённые коммиты

`2005fab` — это merge-коммит, поэтому для его отмены обязательно указывается mainline: `-m 1`.

`62aa3b9` отменялся командой `git revert 62aa3b9`, где 62aa3b9 - это revert-коммит, и его отменяем, чтобы вернуть neighbors.py


- Состояние после первого слияния 
После первого слияния в `HW1` попало всё что было на данный момент в ветке `testing`: а именно новый файл `neighbors.py` 

- Состояние после отмены слияния 
После `git revert -m 1 2005fab` был создан новый коммит `Revert "Merge testing into HW1"`, который отменил изменения, привнесённые веткой `testing`. В результате из ветки `HW1` исчез файл `HW1/neighbors.py`, но он сохранился в ветке `testing`


1. Какой результат вы ожидали? 
Ожидалось что после второго мердж-комита ветка `HW1` обновит своё состояние по всем файлам до `testing`
2. Что произошло на самом деле? 
Ветка `HW1` обновилась только новыми комитами после реверта комита мердже
3. Почему файл neighbors.py не восстановился? 
Потому что первый merge-коммит `2005fab` уже был отменён командой `git revert -m 1 2005fab`. Повторный `git merge testing` не восстанавливает изменения, которые были явно отменены revert-коммитом: для Git удаление `neighbors.py` уже учтено в истории.
4. Какой командой вы восстановили его? 
 Восстановление выполнено отменой самого revert-коммита:
   ```
   git revert 62aa3b9
   git push
   ```
   Отмена revert возвращает изменения, которые он отменил - то есть файл `HW1/neighbors.py` снова появляется в ветке `HW1`
