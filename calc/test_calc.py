import pytest
from CalcPage import CalcPage


@pytest.mark.parametrize('num_1, num_2, symbol', [
    (7, 8, '+'),
    (6, 2, '-'),
    (5, 4, 'x'),
    (9, 3, '÷')
])
def test_calc_button_and_result(driver, num_1, num_2, symbol):
    calc = CalcPage(driver)
    calc.open()
    calc.set_delay(5)
    calc.result_on_calc(num_1, num_2, symbol)
