"""Расчёт стоимости поездки без ошибок округления."""


def _positive_integer(value: int, field: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(f"{field} должно быть целым числом")
    if value <= 0:
        raise ValueError(f"{field} должно быть больше нуля")
    return value


class RideFare:
    """Стоимость поездки по фиксированной цене за одного пассажира."""

    def __init__(self, price_kopecks: int, passengers: int = 1) -> None:
        self._price = _positive_integer(price_kopecks, "Значение тарифа")
        self.passengers = passengers

    @property
    def passengers(self) -> int:
        """Число пассажиров в заказе."""
        return self._passengers

    @passengers.setter
    def passengers(self, value: int) -> None:
        self._passengers = _positive_integer(value, "Число пассажиров")

    @property
    def total_kopecks(self) -> int:
        """Итог в копейках пересчитывается при каждом чтении."""
        return self._price * self.passengers

    @property
    def receipt(self) -> str:
        """Сумма для печати в чеке."""
        rubles, kopecks = divmod(self.total_kopecks, 100)
        return f"{rubles},{kopecks:02d} ₽"
