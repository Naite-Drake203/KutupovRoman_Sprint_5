from selenium.webdriver.common.by import By


class CommonLocators:
    """Общие локаторы для шапки сайта (присутствуют на всех страницах)"""
    # Используем contains для динамического класса
    logo_btn = (By.XPATH, ".//div[contains(@class, 'AppHeader_header__logo')]")
    constructor_btn = (By.XPATH, ".//p[text()='Конструктор']")
    order_feed_btn = (By.XPATH, ".//p[text()='Лента Заказов']")
    personal_account_btn = (By.XPATH, ".//p[text()='Личный Кабинет']")


class MainPageLocators:
    """Главная страница"""
    main_form = (By.XPATH, ".//main[contains(@class, 'App_componentContainer')]")
    login_account_btn = (By.XPATH, ".//button[text()='Войти в аккаунт']")
    
    # Кнопки переключения разделов
    bun_btn = (By.XPATH, ".//span[text()='Булки']")
    sauces_btn = (By.XPATH, ".//span[text()='Соусы']")
    toppings_btn = (By.XPATH, ".//span[text()='Начинки']")
    
    # Заголовки разделов
    bun_title = (By.XPATH, ".//h2[text()='Булки']")
    sauces_title = (By.XPATH, ".//h2[text()='Соусы']")
    toppings_title = (By.XPATH, ".//h2[text()='Начинки']")
    
    # Списки ингредиентов (ищем как следующий ul после заголовка)
    bun_ul = (By.XPATH, "//h2[text()='Булки']/following-sibling::ul")
    sauces_ul = (By.XPATH, "//h2[text()='Соусы']/following-sibling::ul")
    toppings_ul = (By.XPATH, "//h2[text()='Начинки']/following-sibling::ul")
    
    place_order_button = (By.XPATH, ".//button[text()='Оформить заказ']")


class AuthPageLocators:
    """Форма авторизации"""
    auth_form = (By.XPATH, ".//div[contains(@class, 'Auth_login')]")
    email_input = (By.XPATH, ".//input[@name='email']")
    password_input = (By.XPATH, ".//input[@name='password']")
    login_account_btn = (By.XPATH, ".//button[text()='Войти']")
    registration_btn = (By.XPATH, ".//a[text()='Зарегистрироваться']")
    recover_btn = (By.XPATH, ".//a[text()='Восстановить пароль']")


class RegistrationPageLocators:
    """Форма регистрации"""
    # Поля ввода: ищем по атрибутам name или placeholder
    name_input = (By.XPATH, "//input[@name='name']")
    email_input = (By.XPATH, "//input[@name='email']")
    password_input = (By.XPATH, "//input[@name='password']")
    registration_btn = (By.XPATH, ".//button[text()='Зарегистрироваться']")
    login_account_btn = (By.XPATH, ".//a[text()='Войти']")
    error_message_double_reg = (By.XPATH, ".//p[text()='Такой пользователь уже существует']")
    error_message_incorrect_password = (By.XPATH, ".//p[text()='Некорректный пароль']")


class RecoverPageLocators:
    """Форма восстановления пароля"""
    email_input = (By.XPATH, "//input[@name='email']")
    recover_btn = (By.XPATH, ".//button[text()='Восстановить']")
    login_account_btn = (By.XPATH, ".//a[text()='Войти']")


class PersonalAreaLocators:
    """Форма личного кабинета"""
    profile_form = (By.XPATH, ".//div[contains(@class, 'Account_account')]")
    profile_btn = (By.XPATH, ".//a[text()='Профиль']")
    order_history_btn = (By.XPATH, ".//a[text()='История заказов']")
    exit_btn = (By.XPATH, ".//button[text()='Выход']")
    save_btn = (By.XPATH, ".//button[text()='Сохранить']")
    cancel_btn = (By.XPATH, ".//button[text()='Отмена']")
