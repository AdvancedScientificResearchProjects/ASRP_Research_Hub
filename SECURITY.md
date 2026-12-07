# Безопасность / Security

[asrp.research-hub](README.md) › Безопасность / Security

## РУССКАЯ ВЕРСИЯ

Этот хаб — публичная проекция реестра: в нём нет кода продуктов и секретов, а полные исходные данные
лежат в (часто приватных) репозиториях-исследованиях. Классификация данных хаба приведена в разделе
[«Безопасность» README](README.ru.md#безопасность).

### Как сообщить о проблеме

- Об уязвимостях, утёкших учётных данных, персональных или медицинских данных, попавших в хаб по
  ошибке, сообщайте **приватно** на info@asrp.tech. Не открывайте публичный issue и не описывайте
  проблему в сообщении коммита, pull request или на публичной странице.
- Укажите, что найдено и где (репозиторий и путь, **никогда** не само секретное значение), и что вы
  уже сделали. Если секрет был раскрыт — скажите об этом: его нужно сменить, и когда — решает владелец.
- Агенты сообщают о находке владельцу и останавливаются; они не переписывают историю и не меняют
  видимость репозиториев самостоятельно.

### Что никогда не попадает в репозиторий

- Токены, API-ключи, пароли, приватные ключи, сертификаты, файлы `.env` со значениями.
- Медицинские/физиологические данные конкретного человека — без явного согласия владельца и
  согласия субъекта.
- Персональные контактные данные (кроме публичных авторских подписей статей) и приватные
  абсолютные пути машин.
- Содержимое приватных исследований: хаб ссылается на них, но не копирует их файлы.

---

## ENGLISH VERSION

This hub is a public projection of the registry: it holds no product code and no secrets, and the
full underlying data lives in the (often private) study repositories. The hub's data classification
is in the [README Security section](README.md#security).

### Reporting a problem

- Report vulnerabilities, leaked credentials, and personal or medical data that entered the hub by
  mistake **privately** to info@asrp.tech. Do not open a public issue, and do not describe the
  problem in a commit message, pull request or public page.
- Say what you found and where (repository and path, **never** the secret value itself), and what
  you already did. If a secret was exposed, say so: it must be rotated, and only the owner decides when.
- Agents report the finding to the owner and stop; they do not rewrite history or change repository
  visibility on their own.

### What never enters this repository

- Tokens, API keys, passwords, private keys, certificates, `.env` files with values.
- A named individual's health/physiological data — without explicit owner sign-off and subject consent.
- Personal contact data (other than public author bylines of papers) and private absolute paths of machines.
- The contents of private studies: the hub links to them, it does not copy their files.
