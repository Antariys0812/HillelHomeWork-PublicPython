import pytest
from Lesson24.Homework24 import ApiSession

class TestCarSearch:

    @pytest.fixture(scope='class')
    def token(self):
        obj1 = ApiSession()
        obj1.get_token()
        yield obj1

    @pytest.mark.parametrize("sort_by, limit", [
        ("brand", 10),
        ("year", 1),
        ("engine_volume", 5),
        ("price", 20),
        ("brand", 25),
        ("price", 1),
        ("year", 25)])

    def test_all_cars(self, token, sort_by, limit):
       resp = token.get_cars(path='/cars', params={"sort_by":sort_by, "limit": limit})
       assert len(resp) == limit, f"Кількість записів не збігається із заданим лімітом '{limit}'"
       values = [car[sort_by] for car in resp]
       assert values == sorted(values), f"Машини не відсортовані по параметру '{sort_by}'"

