"""Тесты получения курсов и декораторов."""

import csv
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

import yaml

from main import Component, CsvDecorator, CurrencyRates, YamlDecorator


RATES = [{"code": "USD", "name": "Доллар США", "nominal": 1,
          "value": "75,1234"}]
XML = """<?xml version="1.0" encoding="UTF-8"?>
<ValCurs><Valute><CharCode>USD</CharCode><Nominal>1</Nominal>
<Name>Доллар США</Name><Value>75,1234</Value></Valute></ValCurs>
""".encode("utf-8")


class FakeRates(Component):
    """Источник данных для проверки декораторов без сети."""

    def operation(self) -> str:
        """Вернуть пример курсов в JSON."""
        return json.dumps(RATES, ensure_ascii=False)


class TestCurrencyRates(unittest.TestCase):
    """Проверить получение и преобразование ответа ЦБ."""

    @patch("main.urlopen")
    def test_rates_json(self, urlopen: MagicMock) -> None:
        """Данные из XML возвращаются в JSON с русскими названиями."""
        urlopen.return_value.__enter__.return_value.read.return_value = XML
        self.assertEqual(json.loads(CurrencyRates().operation()), RATES)
        urlopen.assert_called_once_with(CurrencyRates.URL, timeout=10)

    @patch("main.urlopen")
    def test_empty_rates(self, urlopen: MagicMock) -> None:
        """Пустой ответ с правильным XML даёт пустой список."""
        urlopen.return_value.__enter__.return_value.read.return_value = (
            b"<ValCurs></ValCurs>"
        )
        self.assertEqual(json.loads(CurrencyRates().operation()), [])

    def test_abstract_interface(self) -> None:
        """Нельзя создать компонент без реализации operation."""
        with self.assertRaises(TypeError):
            Component()


class TestYamlDecorator(unittest.TestCase):
    """Проверить преобразование и сохранение YAML."""

    def test_operation(self) -> None:
        """YAML содержит исходные данные."""
        result = YamlDecorator(FakeRates()).operation()
        self.assertEqual(yaml.safe_load(result), RATES)

    def test_save(self) -> None:
        """Файл YAML сохраняется и читается обратно."""
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "rates.yaml"
            YamlDecorator(FakeRates()).save(path)
            self.assertEqual(yaml.safe_load(path.read_text(encoding="utf-8")),
                             RATES)


class TestCsvDecorator(unittest.TestCase):
    """Проверить преобразование и сохранение CSV."""

    def test_operation(self) -> None:
        """CSV содержит заголовок и данные валюты."""
        result = CsvDecorator(FakeRates()).operation()
        rows = list(csv.DictReader(io.StringIO(result)))
        self.assertEqual(rows, [{**RATES[0], "nominal": "1"}])

    def test_save(self) -> None:
        """Файл CSV сохраняется и читается обратно."""
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "rates.csv"
            CsvDecorator(FakeRates()).save(path)
            with path.open(encoding="utf-8", newline="") as file:
                self.assertEqual(list(csv.DictReader(file)),
                                 [{**RATES[0], "nominal": "1"}])


if __name__ == "__main__":
    unittest.main()
