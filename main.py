# Курсовая работа «Резервное копирование»

import json
import requests
import logging

cat_ids = []
dict_json = {}

# Конфигурируем логирование
logging.basicConfig(level=logging.DEBUG, filename="py_log.log",filemode="w")

# Узнать количество картинок на сайте cataas.com
resp = requests.get('https://cataas.com/api/count')
total_count = resp.json()['count']
print (f'На сайте cataas.com обнаружено {total_count} картинок.')
count = input('Введите количество картинок для архивирования на Яндекс.Диске: ')

# Получить список идентификаторов заданного количества картинок на сайте cataas.com
cats = requests.get(f'https://cataas.com/api/cats?limit={count}&skip=0')
for cat in cats.json():
    cat_ids.append(cat['id'])

# Ввести OAuth-токен API Яндекс.Диска
token = input('Введите токен: ')
headers = {'Authorization': token}

for cat_id in cat_ids:
    text = input('Введите текст для картинки: ')
    filename = text  + '.jpg'
    # Адрес для получения картинки с заданным идентификатором и текстом
    cat_url = 'https://cataas.com/cat/' + cat_id + '/says/' + text
    response = requests.get(cat_url)
    # Формирование данных о загруженных картинках для выходного json файла: {имя файла: размер файла}.
    dict_json[filename] = response.headers['Content-Length']
    # Адрес для загрузки картинки на Яндекс.Диск
    yd_path = 'https://cloud-api.yandex.net/v1/disk/resources/upload'
    params = {'path': f'fpy-134/{filename}', 'url': cat_url}
    response_2 = requests.post(yd_path, params=params, headers=headers)
    logging.debug(response_2) # Логирование ответа сервера Яндекс.Диска
# Формирование выходного json-файла с данными о загруженных на Яндекс.Диск файлах (имя и размер в байтах)
with open('images/info.json', 'w') as f:
    json.dump(dict_json, f, ensure_ascii=False, indent=2)
