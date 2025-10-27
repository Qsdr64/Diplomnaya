import pytest
import requests
import allure
from env import BASE_URL, API_TOKEN


@pytest.mark.api
@allure.title("Получение заголовков для API-запроса")
@allure.description("Функция возвращает заголовки с API-ключом")
@allure.feature("API")
@allure.severity(allure.severity_level.NORMAL)
def get_headers():
    with allure.step("Формируем заголовки с API-ключом"):
        return {
            'X-API-KEY': API_TOKEN
        }


@pytest.mark.api
@allure.title("Поиск по полному названию 'мстители'")
@allure.description("Отправка запроса с полным названием фильма")
@allure.feature("API поиск")
@allure.severity(allure.severity_level.CRITICAL)
def test_search_kir():
    headers = get_headers()
    params = {
            'query': 'мстители',
            'page': 1,
            'limit': 1
        }
    with allure.step("Отправляем GET-запрос к API для поиска 'мстители'"):
        response = requests.get(BASE_URL, headers=headers, params=params)
    with allure.step("Проверяем статус код ответа"):
        assert response.status_code == 200


@pytest.mark.api
@allure.title("Поиск по латинице 'Evil'")
@allure.description("Отправка запроса с латинским названием фильма")
@allure.feature("API поиск")
@allure.severity(allure.severity_level.CRITICAL)
def test_search_latin():
    headers = get_headers()
    params = {
        'query': 'Evil',
        'page': 1,
        'limit': 1
    }
    with allure.step("Отправляем GET-запрос к API для поиска 'Evil'"):
        response = requests.get(BASE_URL, headers=headers, params=params)
    with allure.step("Проверяем статус код ответа"):
        assert response.status_code == 200


@pytest.mark.api
@pytest.mark.api
@allure.title("Поиск по частичному названию 'мст'")
@allure.description("Отправка запроса с частичным названием фильма")
@allure.feature("API поиск")
@allure.severity(allure.severity_level.CRITICAL)
def test_search_partial():
    headers = get_headers()
    params = {
        'query': 'мст',
        'page': 1,
        'limit': 1
    }
    with allure.step("Отправляем GET-запрос для частичного совпадения 'мст'"):
        response = requests.get(BASE_URL, headers=headers, params=params)
    with allure.step("Проверяем статус код ответа"):
        assert response.status_code == 200


@pytest.mark.api
@allure.title("Поиск с пустым запросом")
@allure.description("Отправка запроса с пустым query")
@allure.feature("API поиск")
@allure.severity(allure.severity_level.MINOR)
def test_search_none():
    headers = get_headers()
    params = {
        'query': '',
        'page': 1,
        'limit': 1
    }
    with allure.step("Отправляем GET-запрос с пустым query"):
        response = requests.get(BASE_URL, headers=headers, params=params)
    with allure.step("Проверяем статус код ответа"):
        assert response.status_code == 200


@pytest.mark.api
@allure.title("Поиск по числовому значению '1323124221'")
@allure.description("Отправка запроса с числовым значением в query")
@allure.feature("API поиск")
@allure.severity(allure.severity_level.CRITICAL)
def test_search_int():
    headers = get_headers()
    params = {
        'query': '1323124221',
        'page': 1,
        'limit': 1
    }
    with allure.step("Отправляем GET-запрос с числовым query"):
        response = requests.get(BASE_URL, headers=headers, params=params)
    with allure.step("Проверяем статус код ответа"):
        assert response.status_code == 200
