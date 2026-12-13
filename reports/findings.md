# Реестр замечаний

Стадии: **before** (исходник), **parseable** (исправлен один отступ), **after** (итог). Номера строк относятся к соответствующей версии. Одинаковые сообщения объединены.

Полный вывод: [до](before/checks.md), [после отступа](parseable/checks.md), [итог](after/checks.md). Причины исправлений: [REPORT.md](../REPORT.md).

Все обязательные проверки после исправлений возвращают 0. Сканирования tests сохраняют коды Vulture 3 и Bandit 1.

## Black и pytest

| Проверка | До | После отступа | Итог | Решение |
|---|---|---|---|---|
| Black | 12 файлов требуют форматирования, 1 не разбирается | Требуется форматирование | 20 файлов без изменений | Исправлен отступ call_register, выполнен Black |
| pytest | 4 ошибки сбора | 60 failed, 11 passed | 138 passed | Исправлены отступ, runtime-ошибки; добавлены регрессионные тесты |

## flake8

Итог: stdout пуст, код 0.

| Стадия | Сообщение | Решение |
|---|---|---|
| before, parseable | src/ru/hse/Account.py:1:1: F401 'string' imported but unused | Импорт удалён |
| before, parseable | src/ru/hse/Account.py:15:13: F821 undefined name 'random' | Удалена неиспользуемая генерация ключа или отладочная ветка timeout |
| before, parseable | src/ru/hse/Account.py:31:80: E501 line too long (81 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/Account.py:40:80: E501 line too long (83 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/Account.py:45:80: E501 line too long (82 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/Account.py:47:80: E501 line too long (80 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/Account.py:55:80: E501 line too long (80 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/Account.py:65:80: E501 line too long (82 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/Account.py:67:80: E501 line too long (80 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/Account.py:86:80: E501 line too long (82 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/Account.py:88:80: E501 line too long (80 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/Account.py:91:37: W292 no newline at end of file | Форматирование Black |
| before, parseable | src/ru/hse/IAccountDataSource.py:8:80: E501 line too long (86 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/IAccountDataSource.py:12:80: E501 line too long (85 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/IAccountDataSource.py:17:13: W292 no newline at end of file | Форматирование Black |
| before, parseable | src/ru/hse/IAuthorizationSource.py:21:13: W292 no newline at end of file | Форматирование Black |
| before, parseable | src/ru/hse/OperationException.py:9:34: W292 no newline at end of file | Форматирование Black |
| before, parseable | src/ru/hse/OperationResponse.py:3:1: F401 'typing.Optional' imported but unused | Импорт удалён |
| before, parseable | src/ru/hse/OperationResponse.py:3:1: F401 'typing.Union' imported but unused | Импорт удалён |
| before, parseable | src/ru/hse/OperationResponse.py:5:1: F401 'javaobj' imported but unused | Импорт удалён |
| before, parseable | src/ru/hse/OperationResponse.py:9:1: F401 'javaobj.v2.transformers.JavaInt' imported but unused | Импорт удалён |
| before, parseable | src/ru/hse/OperationResponse.py:67:80: E501 line too long (93 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/OperationResponse.py:69:80: E501 line too long (86 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/OperationResponse.py:69:82: E203 whitespace before ':' | Исключение E203 для совместимости с Black |
| before, parseable | src/ru/hse/OperationResponse.py:87:80: E501 line too long (81 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/OperationResponse.py:130:1: E305 expected 2 blank lines after class or function definition, found 1 | Форматирование Black |
| before, parseable | src/ru/hse/OperationResponse.py:130:80: E501 line too long (102 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/OperationResponse.py:131:80: E501 line too long (125 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/OperationResponse.py:132:80: E501 line too long (103 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/OperationResponse.py:133:80: E501 line too long (93 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/OperationResponse.py:134:80: E501 line too long (107 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/OperationResponse.py:135:80: E501 line too long (87 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/OperationResponse.py:136:80: E501 line too long (89 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/OperationResponse.py:137:80: E501 line too long (101 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/OperationResponse.py:138:80: E501 line too long (107 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/OperationResponse.py:139:80: E501 line too long (100 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/OperationResponse.py:140:80: E501 line too long (105 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/OperationResponse.py:140:106: W292 no newline at end of file | Форматирование Black |
| before | src/ru/hse/client/AccountManager.py:117:75: E999 IndentationError: unindent does not match any outer indentation level | Отступ call_register восстановлен |
| before, parseable | src/ru/hse/client/ApiClient.py:1:1: F401 'contextlib.closing' imported but unused | Импорт удалён |
| before, parseable | src/ru/hse/client/ApiClient.py:2:1: F401 'urllib.parse.urlencode' imported but unused | Импорт удалён |
| before, parseable | src/ru/hse/client/ApiClient.py:16:80: E501 line too long (86 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/client/ApiClient.py:17:80: E501 line too long (84 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/client/ApiClient.py:31:16: F821 undefined name 'timeout' | Удалена неиспользуемая генерация ключа или отладочная ветка timeout |
| before, parseable | src/ru/hse/client/ApiClient.py:36:80: E501 line too long (81 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/client/ApiClient.py:41:5: E303 too many blank lines (2) | Форматирование Black |
| before, parseable | src/ru/hse/client/ApiClient.py:58:80: E501 line too long (81 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/client/ApiClient.py:69:80: E501 line too long (111 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/client/ApiClient.py:73:80: E501 line too long (81 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/client/ApiClient.py:89:80: E501 line too long (81 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/client/ApiClient.py:95:1: W293 blank line contains whitespace | Форматирование Black |
| before, parseable | src/ru/hse/client/ApiClient.py:114:80: E501 line too long (81 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/client/ApiClient.py:134:80: E501 line too long (81 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/client/ApiClient.py:136:80: W292 no newline at end of file | Форматирование Black |
| before, parseable | src/ru/hse/client/Client.py:11:80: E501 line too long (83 > 79 characters) | Black и предел 88 символов |
| before, parseable | src/ru/hse/client/Client.py:103:28: W292 no newline at end of file | Форматирование Black |
| parseable | src/ru/hse/client/AccountManager.py:1:1: F401 'atexit' imported but unused | Импорт удалён |
| parseable | src/ru/hse/client/AccountManager.py:2:1: F401 'threading' imported but unused | Импорт удалён |
| parseable | src/ru/hse/client/AccountManager.py:4:1: F401 'collections' imported but unused | Импорт удалён |
| parseable | src/ru/hse/client/AccountManager.py:5:1: F401 'typing.Dict' imported but unused | Импорт удалён |
| parseable | src/ru/hse/client/AccountManager.py:14:1: F811 redefinition of unused 'Lock' from line 3 | Повторный импорт Lock удалён |
| parseable | src/ru/hse/client/AccountManager.py:19:80: E501 line too long (93 > 79 characters) | Black и предел 88 символов |
| parseable | src/ru/hse/client/AccountManager.py:32:80: E501 line too long (87 > 79 characters) | Black и предел 88 символов |
| parseable | src/ru/hse/client/AccountManager.py:34:80: E501 line too long (97 > 79 characters) | Black и предел 88 символов |
| parseable | src/ru/hse/client/AccountManager.py:36:80: E501 line too long (93 > 79 characters) | Black и предел 88 символов |
| parseable | src/ru/hse/client/AccountManager.py:42:80: E501 line too long (112 > 79 characters) | Black и предел 88 символов |
| parseable | src/ru/hse/client/AccountManager.py:48:80: E501 line too long (120 > 79 characters) | Black и предел 88 символов |
| parseable | src/ru/hse/client/AccountManager.py:65:80: E501 line too long (115 > 79 characters) | Black и предел 88 символов |
| parseable | src/ru/hse/client/AccountManager.py:70:80: E501 line too long (112 > 79 characters) | Black и предел 88 символов |
| parseable | src/ru/hse/client/AccountManager.py:76:80: E501 line too long (153 > 79 characters) | Black и предел 88 символов |
| parseable | src/ru/hse/client/AccountManager.py:88:59: E225 missing whitespace around operator | Форматирование Black |
| parseable | src/ru/hse/client/AccountManager.py:94:80: E501 line too long (115 > 79 characters) | Black и предел 88 символов |
| parseable | src/ru/hse/client/AccountManager.py:102:80: E501 line too long (82 > 79 characters) | Black и предел 88 символов |
| parseable | src/ru/hse/client/AccountManager.py:106:80: E501 line too long (86 > 79 characters) | Black и предел 88 символов |
| parseable | src/ru/hse/client/AccountManager.py:114:80: E501 line too long (102 > 79 characters) | Black и предел 88 символов |
| parseable | src/ru/hse/client/AccountManager.py:115:80: E501 line too long (90 > 79 characters) | Black и предел 88 символов |
| parseable | src/ru/hse/client/AccountManager.py:126:80: E501 line too long (86 > 79 characters) | Black и предел 88 символов |
| parseable | src/ru/hse/client/AccountManager.py:135:80: E501 line too long (102 > 79 characters) | Black и предел 88 символов |
| parseable | src/ru/hse/client/AccountManager.py:136:80: E501 line too long (90 > 79 characters) | Black и предел 88 символов |
| parseable | src/ru/hse/client/AccountManager.py:142:80: E501 line too long (98 > 79 characters) | Black и предел 88 символов |
| parseable | src/ru/hse/client/AccountManager.py:151:80: E501 line too long (98 > 79 characters) | Black и предел 88 символов |
| parseable | src/ru/hse/client/AccountManager.py:155:80: E501 line too long (112 > 79 characters) | Black и предел 88 символов |
| parseable | src/ru/hse/client/AccountManager.py:159:80: E501 line too long (109 > 79 characters) | Black и предел 88 символов |
| parseable | src/ru/hse/client/AccountManager.py:174:80: E501 line too long (121 > 79 characters) | Black и предел 88 символов |
| parseable | src/ru/hse/client/AccountManager.py:183:80: E501 line too long (84 > 79 characters) | Black и предел 88 символов |

## Сложность

Итог: stdout пуст, код 0. Значения функций: [complexity.md](complexity.md).

| Стадия | Сообщение | Решение |
|---|---|---|
| before, parseable | src/ru/hse/Account.py:25:5: CCR001 Cognitive complexity is too high (11 > 7) | Выделена нормализация ответа |
| before, parseable | src/ru/hse/Account.py:49:5: CCR001 Cognitive complexity is too high (8 > 7) | Выделена нормализация ответа |
| before, parseable | src/ru/hse/Account.py:69:5: CCR001 Cognitive complexity is too high (9 > 7) | Выделена нормализация ответа |
| before, parseable | src/ru/hse/OperationResponse.py:56:5: CCR001 Cognitive complexity is too high (8 > 7) | Выделен декодер тела |

## Pyrefly

Итог: 0 errors. Полные пояснения типов и фрагменты кода находятся в журналах.

| Стадия | Место | Сообщение | Решение |
|---|---|---|---|
| before, parseable | src/ru/hse/Account.py:15:13 | ERROR Could not find name `random` [unknown-name] | C.1: удалено неиспользуемое состояние _private_key с ошибочной генерацией. |
| before, parseable | src/ru/hse/Account.py:17:13 | ERROR Cannot set item in `list[None]` [unsupported-operation] | C.1: удалено неиспользуемое состояние _private_key с ошибочной генерацией. |
| before, parseable | src/ru/hse/OperationResponse.py:103:20 | ERROR Expected a callable, got `str` [not-callable] | C.2: __str__ возвращает строку, не вызывает её. |
| before, parseable | src/ru/hse/OperationResponse.py:114:9 | ERROR Instance method `helper_function` must accept the instance as its first positional parameter [bad-function-definition] | C.3: неиспользуемый некорректный метод удалён. |
| before | src/ru/hse/client/AccountManager.py:42:13 | ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute] | C.4: восстановлены отступы AccountManager; методы и пути возврата видны анализатору. |
| before | src/ru/hse/client/AccountManager.py:48:17 | ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute] | C.4: восстановлены отступы AccountManager; методы и пути возврата видны анализатору. |
| before | src/ru/hse/client/AccountManager.py:52:24 | ERROR Object of class `AccountManager` has no attribute `call_register` [missing-attribute] | C.4: восстановлены отступы AccountManager; методы и пути возврата видны анализатору. |
| before | src/ru/hse/client/AccountManager.py:63:25 | ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute] | C.4: восстановлены отступы AccountManager; методы и пути возврата видны анализатору. |
| before | src/ru/hse/client/AccountManager.py:65:25 | ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute] | C.4: восстановлены отступы AccountManager; методы и пути возврата видны анализатору. |
| before, parseable | src/ru/hse/client/AccountManager.py:65:106 | ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count] | C.5: OperationException получает один OperationResponse вместо неверных аргументов. |
| before | src/ru/hse/client/AccountManager.py:70:13 | ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute] | C.4: восстановлены отступы AccountManager; методы и пути возврата видны анализатору. |
| before | src/ru/hse/client/AccountManager.py:76:17 | ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute] | C.4: восстановлены отступы AccountManager; методы и пути возврата видны анализатору. |
| before | src/ru/hse/client/AccountManager.py:80:24 | ERROR Object of class `AccountManager` has no attribute `call_login` [missing-attribute] | C.4: восстановлены отступы AccountManager; методы и пути возврата видны анализатору. |
| before | src/ru/hse/client/AccountManager.py:92:25 | ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute] | C.4: восстановлены отступы AccountManager; методы и пути возврата видны анализатору. |
| before | src/ru/hse/client/AccountManager.py:94:25 | ERROR Object of class `AccountManager` has no attribute `register_exception` [missing-attribute] | C.4: восстановлены отступы AccountManager; методы и пути возврата видны анализатору. |
| before, parseable | src/ru/hse/client/AccountManager.py:94:106 | ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count] | C.5: OperationException получает один OperationResponse вместо неверных аргументов. |
| before | src/ru/hse/client/AccountManager.py:97:55 | ERROR Function declared to return `OperationResponse`, but one or more paths are missing an explicit `return` [bad-return] | C.4: восстановлены отступы AccountManager; методы и пути возврата видны анализатору. |
| before | src/ru/hse/client/AccountManager.py:117:1 | ERROR Parse error: unindent does not match any outer indentation level [parse-error] | C.4: восстановлены отступы AccountManager; методы и пути возврата видны анализатору. |
| before | src/ru/hse/client/AccountManager.py:117:56 | ERROR Function declared to return `OperationResponse`, but one or more paths are missing an explicit `return` [bad-return] | C.4: восстановлены отступы AccountManager; методы и пути возврата видны анализатору. |
| before | src/ru/hse/client/AccountManager.py:138:1 | ERROR Parse error: unindent does not match any outer indentation level [parse-error] | C.4: восстановлены отступы AccountManager; методы и пути возврата видны анализатору. |
| before | src/ru/hse/client/AccountManager.py:138:48 | ERROR Function declared to return `OperationResponse`, but one or more paths are missing an explicit `return` [bad-return] | C.4: восстановлены отступы AccountManager; методы и пути возврата видны анализатору. |
| before | src/ru/hse/client/AccountManager.py:153:5 | ERROR Parse error: unindent does not match any outer indentation level [parse-error] | C.4: восстановлены отступы AccountManager; методы и пути возврата видны анализатору. |
| before | src/ru/hse/client/AccountManager.py:153:43 | ERROR Function declared to return `bool`, but one or more paths are missing an explicit `return` [bad-return] | C.4: восстановлены отступы AccountManager; методы и пути возврата видны анализатору. |
| before, parseable | src/ru/hse/client/AccountManager.py:174:63 | ERROR Missing argument `resp` in function `ru.hse.OperationException.OperationException.__init__` [missing-argument] | C.5: OperationException получает один OperationResponse вместо неверных аргументов. |
| before, parseable | src/ru/hse/client/AccountManager.py:174:64 | ERROR Unexpected keyword argument `code` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword] | C.5: OperationException получает один OperationResponse вместо неверных аргументов. |
| before, parseable | src/ru/hse/client/AccountManager.py:174:107 | ERROR Unexpected keyword argument `body` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword] | C.5: OperationException получает один OperationResponse вместо неверных аргументов. |
| before | src/ru/hse/client/AccountManager.py:177:1 | ERROR Parse error: unindent does not match any outer indentation level [parse-error] | C.4: восстановлены отступы AccountManager; методы и пути возврата видны анализатору. |
| before | src/ru/hse/client/AccountManager.py:181:5 | ERROR Parse error: unindent does not match any outer indentation level [parse-error] | C.4: восстановлены отступы AccountManager; методы и пути возврата видны анализатору. |
| before | src/ru/hse/client/AccountManager.py:184:1 | ERROR Parse error: Expected dedent, found end of file [parse-error] | C.4: восстановлены отступы AccountManager; методы и пути возврата видны анализатору. |
| before | src/ru/hse/client/ApiClient.py:5:8 | WARN Cannot find type stubs for module `requests` [untyped-import] | C.12: установлены и зафиксированы types-requests. |
| before, parseable | src/ru/hse/client/ApiClient.py:31:16 | ERROR Could not find name `timeout` [unknown-name] | C.10: ошибочная отладочная ветка удалена. |
| before, parseable | src/ru/hse/client/ApiClient.py:33:28 | ERROR Argument `Literal['5']` is not assignable to parameter `seconds` with type `SupportsIndex \| float` in function `time.sleep` [bad-argument-type] | C.10: ошибочная отладочная ветка удалена. |
| before, parseable | src/ru/hse/client/ApiClient.py:41:9 | ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-override-param-name] | C.9: параметр deposit согласован с интерфейсом, JSON сохраняет имя amount. |
| before | src/ru/hse/client/Client.py:20:20 | ERROR Object of class `AccountManager` has no attribute `get_exceptions` [missing-attribute] | C.4: восстановлены отступы AccountManager; методы и пути возврата видны анализатору. |
| before | src/ru/hse/client/Client.py:23:19 | ERROR Object of class `AccountManager` has no attribute `get_exceptions` [missing-attribute] | C.4: восстановлены отступы AccountManager; методы и пути возврата видны анализатору. |
| before | src/ru/hse/client/Client.py:37:20 | ERROR Object of class `AccountManager` has no attribute `get_exceptions` [missing-attribute] | C.4: восстановлены отступы AccountManager; методы и пути возврата видны анализатору. |
| before | src/ru/hse/client/Client.py:40:19 | ERROR Object of class `AccountManager` has no attribute `get_exceptions` [missing-attribute] | C.4: восстановлены отступы AccountManager; методы и пути возврата видны анализатору. |
| before | src/ru/hse/client/Client.py:55:20 | ERROR Object of class `AccountManager` has no attribute `get_exceptions` [missing-attribute] | C.4: восстановлены отступы AccountManager; методы и пути возврата видны анализатору. |
| before | src/ru/hse/client/Client.py:56:18 | ERROR Object of class `AccountManager` has no attribute `logout` [missing-attribute] | C.4: восстановлены отступы AccountManager; методы и пути возврата видны анализатору. |
| before | src/ru/hse/client/Client.py:58:19 | ERROR Object of class `AccountManager` has no attribute `get_exceptions` [missing-attribute] | C.4: восстановлены отступы AccountManager; методы и пути возврата видны анализатору. |
| parseable | src/ru/hse/client/AccountManager.py:52:50 | ERROR Argument `str \| None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_register` [bad-argument-type] | C.6: Optional результата кодирования явно проверяется до вызова метода. |
| parseable | src/ru/hse/client/AccountManager.py:80:47 | ERROR Argument `str \| None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_login` [bad-argument-type] | C.6: Optional результата кодирования явно проверяется до вызова метода. |
| parseable | src/ru/hse/client/AccountManager.py:142:70 | ERROR Argument `Unknown \| None` is not assignable to parameter `active_session` with type `int` in function `ru.hse.IAuthorizationSource.IAuthorizationSource.logout` [bad-argument-type] | C.7: сессия сохраняется в локальную переменную и проверяется до передачи как int. |
| parseable | src/ru/hse/client/Client.py:23:19 | ERROR Cannot index into `Collection[OperationException]` [bad-index] | C.8: get_exceptions аннотирован фактически возвращаемым list, поддерживающим срезы. |
| parseable | src/ru/hse/client/Client.py:40:19 | ERROR Cannot index into `Collection[OperationException]` [bad-index] | C.8: get_exceptions аннотирован фактически возвращаемым list, поддерживающим срезы. |
| parseable | src/ru/hse/client/Client.py:58:19 | ERROR Cannot index into `Collection[OperationException]` [bad-index] | C.8: get_exceptions аннотирован фактически возвращаемым list, поддерживающим срезы. |

## Vulture: src

Итог: stdout пуст, код 0 с документированным whitelist.

| Стадия | Сообщение | Решение |
|---|---|---|
| before | src/ru/hse/Account.py:2: unused import 'Optional' (90% confidence) | C.1/D: Optional в строковой аннотации заменён прямым union-типом; исходная находка была ограничением анализа строки. |
| before | src/ru/hse/Account.py:8: unused class 'Account' (60% confidence) | C.4/D: ложная находка из-за неразбираемого AccountManager; после исправления отступа потребитель виден. |
| before | src/ru/hse/Account.py:19: unused method 'get_login' (60% confidence) | C.4/D: ложная находка из-за неразбираемого AccountManager; после исправления отступа потребитель виден. |
| before | src/ru/hse/Account.py:22: unused method 'get_active_session' (60% confidence) | C.4/D: ложная находка из-за неразбираемого AccountManager; после исправления отступа потребитель виден. |
| before, parseable | src/ru/hse/Account.py:60: unreachable code after 'return' (100% confidence) | C.3/D: подтверждённый мёртвый код удалён. |
| before | src/ru/hse/Account.py:90: unused method 'init_data_storage' (60% confidence) | C.4/D: ложная находка из-за неразбираемого AccountManager; после исправления отступа потребитель виден. |
| before, parseable | src/ru/hse/client/ApiClient.py:1: unused import 'closing' (90% confidence) | A/D: неиспользуемый импорт удалён. |
| before, parseable | src/ru/hse/client/ApiClient.py:2: unused import 'urlencode' (90% confidence) | A/D: неиспользуемый импорт удалён. |
| before, parseable | src/ru/hse/client/ApiClient.py:93: unused method 'ping_server' (60% confidence) | D/E: неиспользуемый дубликат вне интерфейса удалён. |
| before, parseable | src/ru/hse/client/ApiClient.py:96: unused method 'ping' (60% confidence) | D: публичный API сохранён, перечислен конкретной ссылкой в vulture_whitelist.py. |
| before, parseable | src/ru/hse/client/ApiClient.py:96: unused variable 'retry_count' (100% confidence) | D/E: параметр реально используется ping с диапазоном 1-10 и таймаутом. |
| before, parseable | src/ru/hse/client/Client.py:7: unused class 'Client' (60% confidence) | D: публичный API сохранён, перечислен конкретной ссылкой в vulture_whitelist.py. |
| before, parseable | src/ru/hse/client/Client.py:16: unused method 'get_account_manager' (60% confidence) | D: публичный API сохранён, перечислен конкретной ссылкой в vulture_whitelist.py. |
| before, parseable | src/ru/hse/IAuthorizationSource.py:19: unused method 'ping' (60% confidence) | D: публичный API сохранён, перечислен конкретной ссылкой в vulture_whitelist.py. |
| before, parseable | src/ru/hse/IAuthorizationSource.py:20: unused variable 'retry_count' (100% confidence) | D/E: параметр реально используется ping с диапазоном 1-10 и таймаутом. |
| before | src/ru/hse/OperationResponse.py:3: unused import 'Optional' (90% confidence) | A/D: неиспользуемый импорт удалён. |
| before, parseable | src/ru/hse/OperationResponse.py:3: unused import 'Union' (90% confidence) | A/D: неиспользуемый импорт удалён. |
| before, parseable | src/ru/hse/OperationResponse.py:5: unused import 'javaobj' (90% confidence) | A/D: неиспользуемый импорт удалён. |
| before, parseable | src/ru/hse/OperationResponse.py:9: unused import 'JavaInt' (90% confidence) | A/D: неиспользуемый импорт удалён. |
| before, parseable | src/ru/hse/OperationResponse.py:28: unused variable 'ACCOUNT_MANAGER_RESPONSE' (60% confidence) | D: публичный предопределённый ответ сохранён; конкретное имя внесено в whitelist. |
| before, parseable | src/ru/hse/OperationResponse.py:29: unused variable 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence) | D: публичный предопределённый ответ сохранён; конкретное имя внесено в whitelist. |
| before, parseable | src/ru/hse/OperationResponse.py:30: unused variable 'UNDEFINED_ERROR_RESPONSE' (60% confidence) | D: публичный предопределённый ответ сохранён; конкретное имя внесено в whitelist. |
| before, parseable | src/ru/hse/OperationResponse.py:33: unused variable 'SUCCEED_RESPONSE' (60% confidence) | D: публичный предопределённый ответ сохранён; конкретное имя внесено в whitelist. |
| before, parseable | src/ru/hse/OperationResponse.py:34: unused variable 'NO_MONEY_RESPONSE' (60% confidence) | D: публичный предопределённый ответ сохранён; конкретное имя внесено в whitelist. |
| before, parseable | src/ru/hse/OperationResponse.py:35: unused variable 'ENCODING_ERROR_RESPONSE' (60% confidence) | C/D: публичный объект сохранён; его реальные обращения видны анализатору после исправления кода. |
| before, parseable | src/ru/hse/OperationResponse.py:36: unused variable 'ALREADY_INITIATED_RESPONSE' (60% confidence) | D: публичный предопределённый ответ сохранён; конкретное имя внесено в whitelist. |
| before, parseable | src/ru/hse/OperationResponse.py:37: unused variable 'NULL_ARGUMENT_EXCEPTION' (60% confidence) | D: публичный предопределённый ответ сохранён; конкретное имя внесено в whitelist. |
| before, parseable | src/ru/hse/OperationResponse.py:70: unsatisfiable 'if' condition (100% confidence) | C.3/D: подтверждённый мёртвый код удалён. |
| before, parseable | src/ru/hse/OperationResponse.py:114: unused function 'helper_function' (60% confidence) | C.3/D: подтверждённый мёртвый код удалён. |
| before, parseable | src/ru/hse/OperationResponse.py:117: unreachable code after 'return' (100% confidence) | C.3/D: подтверждённый мёртвый код удалён. |
| before, parseable | src/ru/hse/OperationResponse.py:130: unused attribute 'ACCOUNT_MANAGER_RESPONSE' (60% confidence) | D: публичный предопределённый ответ сохранён; конкретное имя внесено в whitelist. |
| before, parseable | src/ru/hse/OperationResponse.py:131: unused attribute 'NO_USER_INCORRECT_PASSWORD_RESPONSE' (60% confidence) | D: публичный предопределённый ответ сохранён; конкретное имя внесено в whitelist. |
| before, parseable | src/ru/hse/OperationResponse.py:132: unused attribute 'UNDEFINED_ERROR_RESPONSE' (60% confidence) | D: публичный предопределённый ответ сохранён; конкретное имя внесено в whitelist. |
| before, parseable | src/ru/hse/OperationResponse.py:135: unused attribute 'SUCCEED_RESPONSE' (60% confidence) | D: публичный предопределённый ответ сохранён; конкретное имя внесено в whitelist. |
| before, parseable | src/ru/hse/OperationResponse.py:136: unused attribute 'NO_MONEY_RESPONSE' (60% confidence) | D: публичный предопределённый ответ сохранён; конкретное имя внесено в whitelist. |
| before, parseable | src/ru/hse/OperationResponse.py:137: unused attribute 'ENCODING_ERROR_RESPONSE' (60% confidence) | C/D: публичный объект сохранён; его реальные обращения видны анализатору после исправления кода. |
| before, parseable | src/ru/hse/OperationResponse.py:138: unused attribute 'ALREADY_INITIATED_RESPONSE' (60% confidence) | D: публичный предопределённый ответ сохранён; конкретное имя внесено в whitelist. |
| before, parseable | src/ru/hse/OperationResponse.py:139: unused attribute 'NULL_ARGUMENT_EXCEPTION' (60% confidence) | D: публичный предопределённый ответ сохранён; конкретное имя внесено в whitelist. |
| parseable | src/ru/hse/client/AccountManager.py:1: unused import 'atexit' (90% confidence) | A/D: неиспользуемый импорт удалён. |
| parseable | src/ru/hse/client/AccountManager.py:5: unused import 'Dict' (90% confidence) | A/D: неиспользуемый импорт удалён. |

## Vulture: tests

Итог: 8 предупреждений, код 3. Ложные срабатывания сохранены.

| Стадия | Сообщение | Решение |
|---|---|---|
| before, parseable | tests/ru/hse/client/TestServerClientSystem.py:24: unused method 'server_for_tests' (60% confidence) | F: autouse fixture обнаруживается pytest, после - остаётся в сыром сканировании. |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:21: unused variable 'encoded_password' (60% confidence) | F: подтверждённое неиспользуемое присваивание удалено; код после - отсутствует. |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:26: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:43: unused variable 'encodedIncorrect' (60% confidence) | F: подтверждённое неиспользуемое присваивание удалено; код после - отсутствует. |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:47: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:76: unused variable 'encodedIncorrect' (60% confidence) | F: подтверждённое неиспользуемое присваивание удалено; код после - отсутствует. |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:80: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:101: unused variable 'encodedIncorrect' (60% confidence) | F: подтверждённое неиспользуемое присваивание удалено; код после - отсутствует. |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:105: unused attribute 'side_effect' (60% confidence) | F: ложная находка на настройке unittest.mock; используется при вызове мока, после - остаётся в сыром сканировании. |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:133: unused variable 'encoded_password' (60% confidence) | F: подтверждённое неиспользуемое присваивание удалено; код после - отсутствует. |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:137: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:138: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:157: unused variable 'encoded_password' (60% confidence) | F: подтверждённое неиспользуемое присваивание удалено; код после - отсутствует. |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:161: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:162: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:185: unused variable 'encoded_password' (60% confidence) | F: подтверждённое неиспользуемое присваивание удалено; код после - отсутствует. |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:189: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:190: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:212: unused variable 'manager' (60% confidence) | F: подтверждённое неиспользуемое присваивание удалено; код после - отсутствует. |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:318: unused variable 'encoded_password' (60% confidence) | F: подтверждённое неиспользуемое присваивание удалено; код после - отсутствует. |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:324: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:325: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:38: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:69: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:109: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:136: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:137: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:169: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:218: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:249: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:23: unused variable 'encoded_password' (60% confidence) | F: подтверждённое неиспользуемое присваивание удалено; код после - отсутствует. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:27: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:48: unused variable 'encoded_password' (60% confidence) | F: подтверждённое неиспользуемое присваивание удалено; код после - отсутствует. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:52: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:68: unused variable 'encoded_password' (60% confidence) | F: подтверждённое неиспользуемое присваивание удалено; код после - отсутствует. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:72: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:73: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:74: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:92: unused variable 'encoded_password' (60% confidence) | F: подтверждённое неиспользуемое присваивание удалено; код после - отсутствует. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:96: unused attribute 'side_effect' (60% confidence) | F: ложная находка на настройке unittest.mock; используется при вызове мока, после - остаётся в сыром сканировании. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:118: unused variable 'encoded_password' (60% confidence) | F: подтверждённое неиспользуемое присваивание удалено; код после - отсутствует. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:122: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:123: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:144: unused variable 'encoded_password' (60% confidence) | F: подтверждённое неиспользуемое присваивание удалено; код после - отсутствует. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:148: unused attribute 'activeSession' (60% confidence) | F: ошибка исправлена на active_session; настоящий атрибут читается кодом приложения. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:165: unused variable 'encoded_password' (60% confidence) | F: подтверждённое неиспользуемое присваивание удалено; код после - отсутствует. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:169: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:170: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:190: unused variable 'encoded_password' (60% confidence) | F: подтверждённое неиспользуемое присваивание удалено; код после - отсутствует. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:194: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:195: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:214: unused variable 'encoded_password' (60% confidence) | F: подтверждённое неиспользуемое присваивание удалено; код после - отсутствует. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:218: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:219: unused attribute 'side_effect' (60% confidence) | F: ложная находка на настройке unittest.mock; используется при вызове мока, после - остаётся в сыром сканировании. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:22: unused variable 'encoded_password' (60% confidence) | F: подтверждённое неиспользуемое присваивание удалено; код после - отсутствует. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:27: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:28: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:44: unused variable 'encoded_password' (60% confidence) | F: подтверждённое неиспользуемое присваивание удалено; код после - отсутствует. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:49: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:50: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:51: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:78: unused variable 'encoded_password' (60% confidence) | F: подтверждённое неиспользуемое присваивание удалено; код после - отсутствует. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:83: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:84: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:107: unused variable 'encoded_password' (60% confidence) | F: подтверждённое неиспользуемое присваивание удалено; код после - отсутствует. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:112: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:113: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:129: unused variable 'encoded_password' (60% confidence) | F: подтверждённое неиспользуемое присваивание удалено; код после - отсутствует. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:134: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:135: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:136: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:153: unused variable 'encoded_password' (60% confidence) | F: подтверждённое неиспользуемое присваивание удалено; код после - отсутствует. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:159: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:160: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:161: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:184: unused variable 'encoded_password' (60% confidence) | F: подтверждённое неиспользуемое присваивание удалено; код после - отсутствует. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:190: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:191: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:192: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:193: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:194: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:223: unused variable 'encoded_password' (60% confidence) | F: подтверждённое неиспользуемое присваивание удалено; код после - отсутствует. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:228: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:229: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:253: unused variable 'encoded_password' (60% confidence) | F: подтверждённое неиспользуемое присваивание удалено; код после - отсутствует. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:259: unused attribute 'side_effect' (60% confidence) | F: ложная находка на настройке unittest.mock; используется при вызове мока, после - остаётся в сыром сканировании. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:263: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:264: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:265: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:292: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:293: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:319: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:320: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:321: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:339: unused variable 'encoded_password' (60% confidence) | F: подтверждённое неиспользуемое присваивание удалено; код после - отсутствует. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:347: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:348: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:349: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:351: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:371: unused variable 'encoded_password' (60% confidence) | F: подтверждённое неиспользуемое присваивание удалено; код после - отсутствует. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:376: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:377: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:378: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:400: unused variable 'encoded_password' (60% confidence) | F: подтверждённое неиспользуемое присваивание удалено; код после - отсутствует. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:406: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:407: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:408: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:409: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:410: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:437: unused variable 'encoded_password' (60% confidence) | F: подтверждённое неиспользуемое присваивание удалено; код после - отсутствует. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:443: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:444: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:471: unused variable 'encoded_password' (60% confidence) | F: подтверждённое неиспользуемое присваивание удалено; код после - отсутствует. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:477: unused attribute 'side_effect' (60% confidence) | F: ложная находка на настройке unittest.mock; используется при вызове мока, после - остаётся в сыром сканировании. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:481: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:482: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:483: unused attribute 'return_value' (60% confidence) | F: ложная находка на настройке unittest.mock; сохранено, после - прямое чтение этого имени в регрессионных тестах делает использование видимым Vulture. |
| after | tests/ru/hse/client/TestServerClientSystem.py:28: unused method 'server_for_tests' (60% confidence) | F: autouse fixture обнаруживается pytest, после - остаётся в сыром сканировании. |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:125: unused attribute 'side_effect' (60% confidence) | F: ложная находка на настройке unittest.mock; используется при вызове мока, после - остаётся в сыром сканировании. |
| after | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:111: unused attribute 'side_effect' (60% confidence) | F: ложная находка на настройке unittest.mock; используется при вызове мока, после - остаётся в сыром сканировании. |
| after | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:266: unused attribute 'side_effect' (60% confidence) | F: ложная находка на настройке unittest.mock; используется при вызове мока, после - остаётся в сыром сканировании. |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:328: unused attribute 'side_effect' (60% confidence) | F: ложная находка на настройке unittest.mock; используется при вызове мока, после - остаётся в сыром сканировании. |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:600: unused attribute 'side_effect' (60% confidence) | F: ложная находка на настройке unittest.mock; используется при вызове мока, после - остаётся в сыром сканировании. |
| after | tests/test_regressions.py:83: unused attribute 'side_effect' (60% confidence) | F: ложная находка на настройке unittest.mock; используется при вызове мока, после - остаётся в сыром сканировании. |
| after | tests/test_regressions.py:206: unused attribute 'server_auth_data' (60% confidence) | F: намеренно устанавливается None для проверки runtime-guard; чтение находится в src, после - остаётся в изолированном сканировании tests. |

## Bandit: src

Итог: No issues identified, код 0. Исключения перечислены в разделе E отчёта.

| Правило | Текст сообщения | Решение |
|---|---|---|
| B101 | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. | Runtime-проверка вместо assert |
| B107 | Possible hardcoded password: '' | Значение по умолчанию заменено на None |
| B113 | Call to requests without timeout | Добавлен timeout=(3.05, 10) |
| B311 | Standard pseudo-random generators are not suitable for security/cryptographic purposes. | Удалена генерация _private_key |
| B403 | Consider possible security implications associated with pickle module. | Точечное исключение: только dumps, без unpickle |
| B404 | Consider possible security implications associated with the subprocess module. | Точечное исключение: импорт для безопасного ping |
| B501 | Call to requests with verify=False disabling SSL certificate checks, security issue. | Удалён verify=False |
| B602 | subprocess call with shell=True identified, security issue. | ping_server удалён; ping запускается без shell |

Места срабатываний:

| Стадия | Место | Правило |
|---|---|---|
| before, parseable | src/ru/hse/Account.py:15:12 | B311 |
| before, parseable | src/ru/hse/OperationResponse.py:2:0 | B403 |
| before, parseable | src/ru/hse/client/ApiClient.py:4:0 | B404 |
| before, parseable | src/ru/hse/client/ApiClient.py:25:23 | B113 |
| before, parseable | src/ru/hse/client/ApiClient.py:53:23 | B501 |
| before, parseable | src/ru/hse/client/ApiClient.py:49:23 | B113 |
| before, parseable | src/ru/hse/client/ApiClient.py:69:23 | B113 |
| before, parseable | src/ru/hse/client/ApiClient.py:81:23 | B113 |
| before, parseable | src/ru/hse/client/ApiClient.py:94:15 | B602 |
| before, parseable | src/ru/hse/client/ApiClient.py:97:15 | B602 |
| before, parseable | src/ru/hse/client/ApiClient.py:105:23 | B113 |
| before, parseable | src/ru/hse/client/ApiClient.py:125:23 | B113 |
| parseable | src/ru/hse/client/AccountManager.py:29:4 | B107 |
| parseable | src/ru/hse/client/AccountManager.py:98:8 | B101 |
| parseable | src/ru/hse/client/AccountManager.py:118:8 | B101 |
| parseable | src/ru/hse/client/AccountManager.py:139:8 | B101 |

## Bandit: tests

Итог: 232 сообщения, код 1. Разбор правил приведён в разделе F отчёта.

| Правило | Текст сообщения | Решение |
|---|---|---|
| B101 | Use of assert detected. The enclosed code will be removed when compiling to optimised byte code. | Проверки pytest; сохранены |
| B105 | Possible hardcoded password: 'somePassword' / Possible hardcoded password: 'test-value' / Possible hardcoded password: 'wrongPassword' | Тестовые пароли; сохранены |
| B110 | Try, Except, Pass detected. | Исправлено: finally и обработка TimeoutExpired |
| B311 | Standard pseudo-random generators are not suitable for security/cryptographic purposes. | Исправлено: логины с UUID4 |
| B404 | Consider possible security implications associated with the subprocess module. | Инфраструктура тестов; сохранено |
| B603 | subprocess call - check for execution of untrusted input. | Доверенный JAR, argv без shell; сохранено |
| B607 | Starting a process with a partial executable path | Исправлено: Java находится через shutil.which |

Места срабатываний:

| Стадия | Место | Правило |
|---|---|---|
| before, parseable | tests/ru/hse/client/TestServerClientSystem.py:5:0 | B404 |
| before, parseable | tests/ru/hse/client/TestServerClientSystem.py:35:18 | B607 |
| before, parseable | tests/ru/hse/client/TestServerClientSystem.py:35:18 | B603 |
| before, parseable | tests/ru/hse/client/TestServerClientSystem.py:53:8 | B110 |
| before, parseable | tests/ru/hse/client/TestServerClientSystem.py:65:16 | B110 |
| before, parseable | tests/ru/hse/client/TestServerClientSystem.py:73:21 | B311 |
| before, parseable | tests/ru/hse/client/TestServerClientSystem.py:80:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerClientSystem.py:81:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerClientSystem.py:87:21 | B311 |
| before, parseable | tests/ru/hse/client/TestServerClientSystem.py:96:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerClientSystem.py:97:8 | B101 |
| before, parseable, after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:20:27 | B105 |
| before, parseable, after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:35:8 | B101 |
| before, parseable, after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:36:8 | B101 |
| before, parseable, after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:37:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:42:29 | B105 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:62:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:63:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:67:12 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:68:12 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:75:29 | B105 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:91:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:92:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:93:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:94:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:95:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:100:29 | B105 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:119:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:120:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:122:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:124:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:125:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:132:27 | B105 |
| before, parseable, after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:148:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:149:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:156:27 | B105 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:173:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:174:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:176:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:177:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:178:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:184:27 | B105 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:202:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:203:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:205:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:206:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:207:8 | B101 |
| before, parseable, after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:220:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:221:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:222:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:224:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:235:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:236:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:237:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:239:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:250:8 | B101 |
| before, parseable, after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:251:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:252:8 | B101 |
| before, parseable, after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:254:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:269:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:270:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:272:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:274:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:276:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:290:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:291:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:292:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:293:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:294:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:307:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:308:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:309:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:310:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:311:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:317:27 | B105 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:338:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:339:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:340:8 | B101 |
| before, parseable, after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:341:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:342:8 | B101 |
| before, parseable, after | tests/ru/hse/client/TestServerlessAccountModuleData.py:27:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:28:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:29:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:49:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:50:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:51:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:52:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:53:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:81:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:82:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:83:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:97:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:98:8 | B101 |
| before, parseable, after | tests/ru/hse/client/TestServerlessAccountModuleData.py:99:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:120:8 | B101 |
| before, parseable, after | tests/ru/hse/client/TestServerlessAccountModuleData.py:121:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:122:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:149:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:150:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:151:8 | B101 |
| before, parseable, after | tests/ru/hse/client/TestServerlessAccountModuleData.py:152:8 | B101 |
| before, parseable, after | tests/ru/hse/client/TestServerlessAccountModuleData.py:153:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:180:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:183:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:186:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:201:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:204:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:207:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:228:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:229:8 | B101 |
| before, parseable, after | tests/ru/hse/client/TestServerlessAccountModuleData.py:230:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:231:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:232:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:260:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:261:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:262:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessAccountModuleData.py:272:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:22:27 | B105 |
| before, parseable, after | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:36:8 | B101 |
| before, parseable, after | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:37:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:47:27 | B105 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:62:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:67:27 | B105 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:86:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:91:27 | B105 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:111:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:117:27 | B105 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:136:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:137:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:138:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:143:27 | B105 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:157:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:158:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:159:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:164:27 | B105 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:180:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:189:27 | B105 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:207:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:208:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:213:27 | B105 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:236:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:237:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:238:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:21:27 | B105 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:38:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:43:27 | B105 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:66:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:67:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:77:27 | B105 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:100:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:101:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:106:27 | B105 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:123:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:128:27 | B105 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:147:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:152:27 | B105 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:176:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:177:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:183:27 | B105 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:212:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:222:27 | B105 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:242:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:252:27 | B105 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:281:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:286:27 | B105 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:306:8 | B101 |
| before, parseable, after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:307:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:308:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:313:27 | B105 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:333:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:338:27 | B105 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:364:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:370:27 | B105 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:392:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:393:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:399:27 | B105 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:426:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:436:27 | B105 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:457:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:459:8 | B101 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:470:27 | B105 |
| before, parseable | tests/ru/hse/client/TestServerlessClientIntegrationData.py:499:8 | B101 |
| after | tests/ru/hse/client/TestServerClientSystem.py:6:0 | B404 |
| after | tests/ru/hse/client/TestServerClientSystem.py:40:22 | B603 |
| after | tests/ru/hse/client/TestServerClientSystem.py:66:8 | B101 |
| after | tests/ru/hse/client/TestServerClientSystem.py:67:8 | B101 |
| after | tests/ru/hse/client/TestServerClientSystem.py:68:8 | B101 |
| after | tests/ru/hse/client/TestServerClientSystem.py:73:8 | B101 |
| after | tests/ru/hse/client/TestServerClientSystem.py:75:8 | B101 |
| after | tests/ru/hse/client/TestServerClientSystem.py:76:8 | B101 |
| after | tests/ru/hse/client/TestServerClientSystem.py:77:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:44:29 | B105 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:64:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:67:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:73:12 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:76:12 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:87:29 | B105 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:104:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:107:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:108:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:111:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:114:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:121:29 | B105 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:142:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:145:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:151:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:154:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:162:27 | B105 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:181:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:184:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:191:27 | B105 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:211:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:214:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:217:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:223:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:230:27 | B105 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:257:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:260:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:263:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:275:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:278:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:281:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:284:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:295:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:298:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:301:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:304:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:315:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:318:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:321:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:324:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:344:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:347:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:350:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:353:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:367:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:370:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:373:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:376:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:379:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:393:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:396:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:399:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:402:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:405:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:412:27 | B105 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:435:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:438:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:441:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:444:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountManagerAuth.py:447:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountModuleData.py:30:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountModuleData.py:33:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountModuleData.py:57:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountModuleData.py:58:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountModuleData.py:61:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountModuleData.py:64:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountModuleData.py:67:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountModuleData.py:102:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountModuleData.py:105:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountModuleData.py:124:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountModuleData.py:127:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountModuleData.py:156:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountModuleData.py:187:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountModuleData.py:188:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountModuleData.py:191:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountModuleData.py:194:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountModuleData.py:197:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountModuleData.py:227:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountModuleData.py:233:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountModuleData.py:248:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountModuleData.py:251:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountModuleData.py:254:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountModuleData.py:277:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountModuleData.py:278:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountModuleData.py:281:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountModuleData.py:284:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountModuleData.py:287:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountModuleData.py:318:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountModuleData.py:321:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountModuleData.py:324:8 | B101 |
| after | tests/ru/hse/client/TestServerlessAccountModuleData.py:336:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:21:27 | B105 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:52:27 | B105 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:70:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:77:27 | B105 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:100:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:107:27 | B105 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:130:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:138:27 | B105 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:160:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:163:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:166:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:173:27 | B105 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:186:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:189:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:190:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:197:27 | B105 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:216:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:228:27 | B105 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:249:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:252:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:259:27 | B105 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:283:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:286:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:287:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:20:27 | B105 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:42:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:47:27 | B105 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:77:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:80:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:95:27 | B105 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:124:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:127:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:134:27 | B105 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:154:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:161:27 | B105 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:185:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:192:27 | B105 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:222:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:225:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:232:27 | B105 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:270:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:285:27 | B105 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:322:27 | B105 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:354:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:361:27 | B105 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:384:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:387:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:390:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:397:27 | B105 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:422:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:429:27 | B105 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:458:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:465:27 | B105 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:493:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:496:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:503:27 | B105 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:539:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:554:27 | B105 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:576:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:579:8 | B101 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:594:27 | B105 |
| after | tests/ru/hse/client/TestServerlessClientIntegrationData.py:626:8 | B101 |
| after | tests/test_check_runner.py:4:0 | B404 |
| after | tests/test_check_runner.py:24:4 | B101 |
| after | tests/test_check_runner.py:28:4 | B101 |
| after | tests/test_check_runner.py:48:4 | B101 |
| after | tests/test_check_runner.py:49:4 | B101 |
| after | tests/test_check_runner.py:50:4 | B101 |
| after | tests/test_check_runner.py:51:4 | B101 |
| after | tests/test_check_runner.py:52:4 | B101 |
| after | tests/test_check_runner.py:57:4 | B101 |
| after | tests/test_check_runner.py:58:4 | B101 |
| after | tests/test_check_runner.py:69:4 | B101 |
| after | tests/test_check_runner.py:70:4 | B101 |
| after | tests/test_check_runner.py:71:4 | B101 |
| after | tests/test_check_runner.py:72:4 | B101 |
| after | tests/test_regressions.py:59:4 | B101 |
| after | tests/test_regressions.py:60:4 | B101 |
| after | tests/test_regressions.py:61:4 | B101 |
| after | tests/test_regressions.py:62:4 | B101 |
| after | tests/test_regressions.py:63:4 | B101 |
| after | tests/test_regressions.py:44:30 | B105 |
| after | tests/test_regressions.py:50:30 | B105 |
| after | tests/test_regressions.py:77:4 | B101 |
| after | tests/test_regressions.py:78:4 | B101 |
| after | tests/test_regressions.py:85:4 | B101 |
| after | tests/test_regressions.py:86:4 | B101 |
| after | tests/test_regressions.py:94:8 | B101 |
| after | tests/test_regressions.py:101:8 | B101 |
| after | tests/test_regressions.py:109:12 | B101 |
| after | tests/test_regressions.py:110:4 | B101 |
| after | tests/test_regressions.py:111:4 | B101 |
| after | tests/test_regressions.py:112:4 | B101 |
| after | tests/test_regressions.py:117:8 | B101 |
| after | tests/test_regressions.py:125:12 | B101 |
| after | tests/test_regressions.py:133:12 | B101 |
| after | tests/test_regressions.py:140:4 | B101 |
| after | tests/test_regressions.py:148:4 | B101 |
| after | tests/test_regressions.py:149:4 | B101 |
| after | tests/test_regressions.py:154:4 | B101 |
| after | tests/test_regressions.py:155:4 | B101 |
| after | tests/test_regressions.py:156:4 | B101 |
| after | tests/test_regressions.py:162:4 | B101 |
| after | tests/test_regressions.py:173:4 | B101 |
| after | tests/test_regressions.py:187:4 | B101 |
| after | tests/test_regressions.py:188:4 | B101 |
| after | tests/test_regressions.py:197:4 | B101 |
| after | tests/test_regressions.py:208:4 | B101 |
| after | tests/test_regressions.py:224:8 | B101 |
| after | tests/test_regressions.py:226:4 | B101 |
| after | tests/test_regressions.py:227:4 | B101 |
| after | tests/test_regressions.py:237:4 | B101 |
| after | tests/test_regressions.py:246:8 | B101 |
| after | tests/test_regressions.py:247:4 | B101 |

После замены shell=True появилось B603 на запуске ping без shell. Для него оставлено точечное исключение после проверки входов и таймаута; обоснование приведено в разделе E.
