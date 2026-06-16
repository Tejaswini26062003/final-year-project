from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select
from webdriver_manager.chrome import ChromeDriverManager
import time

# Initialize the WebDriver
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

try:
    # Navigate to the Magento demo website
    driver.get("https://examplestore.com/")
    time.sleep(2)

    # Click on the create an account link
    create_account_link = driver.find_element(By.LINK_TEXT, "Create an Account")
    create_account_link.click()
    time.sleep(2)

    # Fill in registration details
    first_name_box = driver.find_element(By.ID, "firstname")
    first_name_box.send_keys("John")
    last_name_box = driver.find_element(By.ID, "lastname")
    last_name_box.send_keys("Doe")
    time.sleep(2)
    email_box = driver.find_element(By.ID, "email_address")
    email_box.send_keys("john.doeee@example.com")
    time.sleep(2)
    password_box = driver.find_element(By.ID, "password")
    password_box.send_keys("Testtt@1234")
    time.sleep(2)
    confirm_password_box = driver.find_element(By.ID, "password-confirmation")
    confirm_password_box.send_keys("Testtt@1234")
    time.sleep(2)

    create_account_button = driver.find_element(By.XPATH, "//button[@title='Create an Account']")
    create_account_button.click()
    time.sleep(2)

    # Log out
    logout_link = driver.find_element(By.LINK_TEXT, "Sign Out")
    logout_link.click()
    time.sleep(2)

    # Click on the sign-in link
    signin_link = driver.find_element(By.LINK_TEXT, "Sign In")
    signin_link.click()
    time.sleep(1)

    # Enter login details
    email_box = driver.find_element(By.ID, "email")
    email_box.send_keys("john.doeee@example.com")
    password_box = driver.find_element(By.ID, "pass")
    password_box.send_keys("Testtt@1234")
    password_box.send_keys(Keys.RETURN)
    time.sleep(2)

    # Navigate to the 'Men' section -> 'Tops'
    men_menu = driver.find_element(By.LINK_TEXT, "Men")
    men_menu.click()
    time.sleep(2)

    tops_menu = driver.find_element(By.LINK_TEXT, "Tops")
    tops_menu.click()
    time.sleep(2)

    # Click on a product
    product_link = driver.find_element(By.LINK_TEXT, "Radiant Tee")
    product_link.click()
    time.sleep(2)

    # Add the product to the cart
    add_to_cart_button = driver.find_element(By.ID, "product-addtocart-button")
    add_to_cart_button.click()
    time.sleep(2)

    # Go to the shopping cart
    shopping_cart_link = driver.find_element(By.LINK_TEXT, "shopping cart")
    shopping_cart_link.click()
    time.sleep(2)

    # Proceed to checkout
    proceed_to_checkout_button = driver.find_element(By.ID, "top-cart-btn-checkout")
    proceed_to_checkout_button.click()
    time.sleep(2)

    # Fill in shipping details
    street_address_box = driver.find_element(By.ID, "street_1")
    street_address_box.send_keys("123 Dummy Street")

    city_box = driver.find_element(By.ID, "city")
    city_box.send_keys("Shimoga")

    region_select = Select(driver.find_element(By.ID, "region_id"))
    region_select.select_by_visible_text("Karnataka")

    zip_box = driver.find_element(By.ID, "zip")
    zip_box.send_keys("577416")

    phone_box = driver.find_element(By.ID, "telephone")
    phone_box.send_keys("9876543210")

    # Continue to shipping method
    continue_button = driver.find_element(By.XPATH, "//button[@data-role='opc-continue']")
    continue_button.click()
    time.sleep(2)

    # Select shipping method and continue
    continue_button = driver.find_element(By.XPATH, "//button[@data-role='opc-continue']")
    continue_button.click()
    time.sleep(2)

    # Select payment method - Check / Money Order
    payment_method_radio = driver.find_element(By.XPATH, "//input[@id='checkmo']")
    payment_method_radio.click()

    continue_button = driver.find_element(By.XPATH, "//button[@data-role='opc-continue']")
    continue_button.click()
    time.sleep(2)

    # Place the order
    place_order_button = driver.find_element(By.XPATH, "//button[@title='Place Order']")
    place_order_button.click()
    time.sleep(2)

    # Print the confirmation message
    confirmation_message = driver.find_element(By.CLASS_NAME, "checkout-success")
    print(f"Confirmation message: {confirmation_message.text}")

finally:
    # Close the WebDriver
    driver.quit()