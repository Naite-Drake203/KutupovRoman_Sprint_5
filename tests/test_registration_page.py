from data import RandomData   # Person больше не нужен
from locators import RegistrationPageLocators, AuthPageLocators
from urls import *
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class TestRegistrationPage:

    def test_registration_success(self, driver):
        """Проверка регистрации пользователя"""
        driver.get(URLS.REG_PAGE_URL)
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(RegistrationPageLocators.registration_btn))
        driver.find_element(*RegistrationPageLocators.name_input).send_keys(RandomData.user_name)
        driver.find_element(*RegistrationPageLocators.email_input).send_keys(RandomData.email)
        driver.find_element(*RegistrationPageLocators.password_input).send_keys(RandomData.password)
        driver.find_element(*RegistrationPageLocators.registration_btn).click()
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(AuthPageLocators.login_account_btn))
        login_btn_displayed = driver.find_element(*AuthPageLocators.login_account_btn).is_displayed()
        assert driver.current_url == URLS.AUTH_PAGE_URL
        assert login_btn_displayed

    def test_registration_incorrect_password_check_error(self, driver):
        """Проверка регистрации с паролем менее 6 символов"""
        driver.get(URLS.REG_PAGE_URL)
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(RegistrationPageLocators.registration_btn))
        driver.find_element(*RegistrationPageLocators.name_input).send_keys(RandomData.user_name)
        driver.find_element(*RegistrationPageLocators.email_input).send_keys(RandomData.email)
        driver.find_element(*RegistrationPageLocators.password_input).send_keys("12345")  # короткий пароль как строка
        driver.find_element(*RegistrationPageLocators.registration_btn).click()
        WebDriverWait(driver, 3).until(EC.visibility_of_any_elements_located(RegistrationPageLocators.error_message_incorrect_password))
        error = driver.find_element(*RegistrationPageLocators.error_message_incorrect_password).text
        assert error == 'Некорректный пароль'
        assert driver.current_url == URLS.REG_PAGE_URL

    def test_double_registration_check_error(self, driver):
        """Проверка повторной регистрации того же пользователя"""
        driver.get(URLS.REG_PAGE_URL)
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(RegistrationPageLocators.registration_btn))
        # Генерируем уникальные данные для первого пользователя
        name = RandomData.user_name
        email = RandomData.email
        password = RandomData.password
        driver.find_element(*RegistrationPageLocators.name_input).send_keys(name)
        driver.find_element(*RegistrationPageLocators.email_input).send_keys(email)
        driver.find_element(*RegistrationPageLocators.password_input).send_keys(password)
        driver.find_element(*RegistrationPageLocators.registration_btn).click()
        # После успешной регистрации переходим на страницу входа, но нам нужно снова на регистрацию
        # Поэтому либо выходим, либо просто снова открываем страницу регистрации
        driver.get(URLS.REG_PAGE_URL)
        WebDriverWait(driver, 5).until(EC.visibility_of_element_located(RegistrationPageLocators.registration_btn))
        # Пробуем зарегистрировать те же данные
        driver.find_element(*RegistrationPageLocators.name_input).send_keys(name)
        driver.find_element(*RegistrationPageLocators.email_input).send_keys(email)
        driver.find_element(*RegistrationPageLocators.password_input).send_keys(password)
        driver.find_element(*RegistrationPageLocators.registration_btn).click()
        # Ждём сообщение об ошибке
        WebDriverWait(driver, 3).until(EC.visibility_of_element_located(RegistrationPageLocators.error_message_double_reg))
        error = driver.find_element(*RegistrationPageLocators.error_message_double_reg).text
        assert error == 'Такой пользователь уже существует'
        assert driver.current_url == URLS.REG_PAGE_URL
