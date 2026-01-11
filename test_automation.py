import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common import TimeoutException, NoSuchElementException


@pytest.fixture(scope="module")
def driver_setup():
    driver = webdriver.Chrome()
    driver.maximize_window()
    wait = WebDriverWait(driver, 15)
    action = ActionChains(driver)
    driver.get("https://automationexercise.com/login")
    yield driver, wait, action
    driver.quit()


@pytest.mark.sanity()
@pytest.mark.order(1)
def test_login_valid_credentials(driver_setup):
    driver, wait, _action = driver_setup
    try:
        username_field = wait.until(EC.presence_of_element_located((By.NAME, "email")))
        password_field = wait.until(EC.presence_of_element_located((By.NAME, "password")))


        username_field.send_keys("hagai.tregerman@gmail.com")
        password_field.send_keys("KMsuTYNyY@Q5y")
        password_field.send_keys(Keys.RETURN)

        user_login = wait.until(EC.presence_of_element_located((By.XPATH, "//header[@id='header']//a//b")))
        assert user_login.text == "Hagai Tregerman", "User name does not match; login may have failed."

    except (TimeoutException, NoSuchElementException) as e:
        pytest.fail(f"Test failed due to an unexpected error: {e}")


@pytest.mark.sanity()
@pytest.mark.order(2)
def test_add_products_in_cart(driver_setup):
    driver, wait, action = driver_setup
    try:
        driver.get("https://automationexercise.com/")
        assert "Automation Exercise" in driver.title


        products_link = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[@href='/products']")))
        products_link.click()


        first_product = wait.until(EC.visibility_of_element_located((By.XPATH, "(//p[text()='Blue Top'])[1]")))
        driver.execute_script("arguments[0].scrollIntoView(true);", first_product)
        action.move_to_element(first_product).perform()
        add_to_cart = wait.until(EC.element_to_be_clickable((By.XPATH, "(//a[@data-product-id='1'])[2]")))
        add_to_cart.click()


        continue_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "//button[text()='Continue Shopping']")))
        continue_btn.click()


        second_product = wait.until(EC.visibility_of_element_located((By.XPATH, "(//p[text()='Men Tshirt'])[1]")))
        driver.execute_script("arguments[0].scrollIntoView(true);", second_product)
        action.move_to_element(second_product).perform()
        add_to_cart_2 = wait.until(EC.element_to_be_clickable((By.XPATH, "(//a[@data-product-id='2'])[2]")))
        add_to_cart_2.click()


        view_cart_link = wait.until(EC.element_to_be_clickable((By.XPATH, "//u[text()='View Cart']")))
        view_cart_link.click()


        rows = driver.find_elements(By.XPATH, "//table[@id='cart_info_table']/tbody/tr")
        assert len(rows) == 2, f"Expected 2 products in cart, but found {len(rows)}"


        for i in range(1, 3):
            price = driver.find_element(By.XPATH, f"//tr[@id='product-{i}']//td[@class='cart_price']").text
            quantity = driver.find_element(By.XPATH, f"//tr[@id='product-{i}']//button[@class='disabled']").text
            total = driver.find_element(By.XPATH, f"//tr[@id='product-{i}']//p[@class='cart_total_price']").text

            assert price != "" and quantity == "1"
            print(f"Product {i}: Price={price}, Qty={quantity}, Total={total}")


    except (TimeoutException, NoSuchElementException) as e:
        pytest.fail(f"Test failed due to an unexpected error: {e}")


@pytest.mark.sanity
@pytest.mark.order(3)
def test_logout(driver_setup):
    driver, wait, _action = driver_setup
    try:
        logout_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[@href='/logout']")))
        logout_button.click()

        wait.until(EC.url_contains("/login"))
        assert "/login" in driver.current_url, "Failed to redirect to login page after logout"
    except (TimeoutException, NoSuchElementException) as e:
        pytest.fail(f"Test failed due to an unexpected error: {e}")


if __name__ == "__main__":
    print("This is a placeholder for automation project examples tests.")