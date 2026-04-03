from MainPage import MainPage
from AuthPage import AuthPage
from CatalogPage import CatalogPage
from ContactPage import ContactPage
from FinalPage import FinalPage


def test_shop(driver):
    main = MainPage(driver)
    auth = AuthPage(driver)
    catalog = CatalogPage(driver)
    contact = ContactPage(driver)
    final_page = FinalPage(driver)

    main.open()
    auth.send_login_and_password()
    catalog.add_item_to_cart(
        ['Sauce Labs Backpack', 'Sauce Labs Bolt T-Shirt', 'Sauce Labs Onesie'])
    main.open_cart()
    main.checkout_in_cart()
    contact.send_contacts('Vitalii', 'Koltunov', '208102')
    total_price = final_page.get_total_price()

    assert total_price.endswith('$58.29')
    assert len(final_page.count_cart_item_list()) == 3

    status = final_page.click_finish().get_checkout_status()
    assert status.endswith('Complete!')
