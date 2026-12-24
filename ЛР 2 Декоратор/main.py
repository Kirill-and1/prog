"""Получение курсов валют и преобразование их в разные форматы."""

import csv
import io
import json
from abc import ABC, abstractmethod
from pathlib import Path
from urllib.request import urlopen
from xml.etree import ElementTree

import yaml


class Component(ABC):
    """Общий интерфейс для компонента и декораторов."""

    @abstractmethod
    def operation(self) -> str:
        """Вернуть данные в виде строки."""


class CurrencyRates(Component):
    """Получать курсы валют с сайта Банка России в формате JSON."""

    URL = "https://www.cbr.ru/scripts/XML_daily.asp"

    def operation(self) -> str:
        """Загрузить данные ЦБ и вернуть список валют в формате JSON."""
        with urlopen(self.URL, timeout=10) as response:
            root = ElementTree.fromstring(response.read())

        rates = []
        for currency in root.findall("Valute"):
            rates.append({
                "code": currency.findtext("CharCode", ""),
                "name": currency.findtext("Name", ""),
                "nominal": int(currency.findtext("Nominal", "0")),
                "value": currency.findtext("Value", ""),
            })
        return json.dumps(rates, ensure_ascii=False, indent=2)


class Decorator(Component):
    """Хранить компонент, результат которого преобразует декоратор."""

    def __init__(self, component: Component) -> None:
        """Сохранить оборачиваемый компонент."""
        self.component = component

    def save(self, path: str | Path) -> None:
        """Записать результат в файл в кодировке UTF-8."""
        Path(path).write_text(self.operation(), encoding="utf-8", newline="")


class YamlDecorator(Decorator):
    """Преобразовать JSON с курсами в YAML."""

    def operation(self) -> str:
        """Вернуть курсы в формате YAML."""
        rates = json.loads(self.component.operation())
        return yaml.safe_dump(rates, allow_unicode=True, sort_keys=False)


class CsvDecorator(Decorator):
    """Преобразовать JSON с курсами в CSV."""

    def operation(self) -> str:
        """Вернуть курсы в формате CSV с заголовком."""
        rates = json.loads(self.component.operation())
        output = io.StringIO(newline="")
        writer = csv.DictWriter(
            output, fieldnames=["code", "name", "nominal", "value"]
        )
        writer.writeheader()
        writer.writerows(rates)
        return output.getvalue()


if __name__ == "__main__":
    source = CurrencyRates()
    print(source.operation())
    YamlDecorator(source).save("rates.yaml")
    CsvDecorator(source).save("rates.csv")
