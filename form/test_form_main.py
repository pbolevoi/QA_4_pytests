from FormPage import FormPage

red_color = 'rgb(132, 32, 41)'


def test_fill_form(driver):

    form = FormPage(driver)
    form.open()

    form.set_value('first-name', 'Иван')
    form.set_value('last-name', 'Петров')
    form.set_value('address', 'Ленина, 55-3')
    form.set_value('city', 'Москва')
    form.set_value('country', 'Россия')
    form.set_value('job-position', 'QA')
    form.set_value('company', 'Merion')

    form.submit()

    zipcode = form.get_color('zip-code')
    e_mail = form.get_color('e-mail')
    phone = form.get_color('phone')

    assert zipcode == red_color
    assert e_mail == red_color
    assert phone == red_color
