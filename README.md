# СтройКрафт

Сайт ООО «СтройКрафт» для строительства частных домов и ремонта в Нижнем Тагиле.

- Сайт: https://mihailburmasov.github.io/Stroykraft-site/
- Репозиторий: https://github.com/mihailburmasov/Stroykraft-site
- Контакт: +7 (992) 335-31-42

## Страницы

- `index.html` — главная;
- `stroitelstvo-domov.html` — строительство домов;
- `remont-otdelka.html` — ремонт и отделка;
- `otdelnye-raboty.html` — отдельные работы;
- `kontakty.html` — контакты.
- `politika-konfidentsialnosti.html` — информация об обработке данных.

Сайт статический. Для обновления страниц измените `build.py`, запустите `python build.py`, затем перенесите содержимое `dist/` в корень репозитория и отправьте коммит в `main`. GitHub Pages публикует корень ветки `main`. Проверка внутренних путей: `python check.py` после сборки.

Подробное состояние и открытые вопросы — в [HANDOFF.md](HANDOFF.md).
