import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from env import UI_url
import allure


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.implicitly_wait(50)
    yield driver
    driver.quit()


@allure.title("Тест открытия главной страницы")
@allure.description("Проверка кликабельности логотипа на главной странице")
@allure.feature("Главная страница")
@allure.severity(allure.severity_level.NORMAL)
def test_home(driver):
    with allure.step("Переход на страницу и ожидание логотипа"):
        driver.get(UI_url+'lists/categories/movies/1/')
        wait = WebDriverWait(driver, 20)
        search_logo = wait.until(
            EC.element_to_be_clickable(
                (By.CSS_SELECTOR, '.styles_img__uFl47.kinopoisk-header-logo__img')))
    with allure.step("Клик по логотипу"):
        search_logo.click()


@allure.title("Тест поиска фильма")
@allure.description("Проверка поиска фильма по названию и наличие результатов")
@allure.feature("Поиск фильмов")
@allure.severity(allure.severity_level.CRITICAL)
def test_search_movie(driver):
    with allure.step("Переход на главную страницу"):
        driver.get(UI_url)
    with allure.step("Ввод названия фильма и выполнение поиска"):
        wait = WebDriverWait(driver, 20)
        search_input = wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR, 'input[name="kp_query"]')))
        movie_name = 'мстители'
        search_input.send_keys(movie_name)
        search_input.send_keys(Keys.RETURN)
    with allure.step("Ожидание результатов поиска"):
        results = wait.until(EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, '.search_results .element')))
    with allure.step("Проверка, что результаты найдены"):
        assert len(results) > 0


@allure.title("Тест поиска актера")
@allure.description("Проверка поиска актера и отображения подсказки")
@allure.feature("Поиск актеров")
@allure.severity(allure.severity_level.NORMAL)
def test_search_acter(driver):
    with allure.step("Переход на главную страницу"):
        driver.get(UI_url)
    with allure.step("Ввод имени актера в строку поиска"):
        wait = WebDriverWait(driver, 20)
        search_input = wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR, 'input[name="kp_query"]')))
        acter_name = 'Джонни Дэпп'
        search_input.send_keys(acter_name)
    with allure.step("Проверка отображения подсказки с актером"):
        element = driver.find_element(By.CSS_SELECTOR, "#suggest-item-person-6245")
        assert element.is_displayed()


@allure.title("Тест поиска несуществующего фильма")
@allure.description("Сообщение об отсутствии результатов при ошибке")
@allure.feature("Поиск фильмов")
@allure.severity(allure.severity_level.MINOR)
def test_search_faild(driver):
    with allure.step("Переход на главную страницу"):
        driver.get(UI_url)
    with allure.step("Ввод некорректного названия фильма"):
        wait = WebDriverWait(driver, 20)
        search_input = wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR, 'input[name="kp_query"]')))
        movie_name = 'фывывфыASDsad'
        search_input.send_keys(movie_name)
    with allure.step("Проверка сообщения о неподходящих результатах"):
        assert driver.find_element(
            By.XPATH, "//*[contains(@class, 'emptySuggest')]").text == "По вашему запросу ничего не найдено"


@allure.title("Тест поиска с латиницей")
@allure.description("Проверка поиска фильма с латинским названием")
@allure.feature("Поиск фильмов")
@allure.severity(allure.severity_level.CRITICAL)
def test_search_movie_latin(driver):
    with allure.step("Переход на главную страницу"):
        driver.get(UI_url)
    with allure.step("Ввод латинского названия фильма и выполнение поиска"):
        wait = WebDriverWait(driver, 20)
        search_input = wait.until(EC.presence_of_element_located(
            (By.CSS_SELECTOR, 'input[name="kp_query"]')))
        movie_name = 'Evil'
        search_input.send_keys(movie_name)
        search_input.send_keys(Keys.RETURN)
    with allure.step("Ожидание результатов поиска"):
        results = wait.until(EC.presence_of_all_elements_located(
            (By.CSS_SELECTOR, '.search_results .element')))
    with allure.step("Проверка, что результаты найдены"):
        assert len(results) > 0
