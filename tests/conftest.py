import pytest
from itertools import cycle
from bank_operator_simulator import models


@pytest.fixture
def sample_bank() -> models.Bank:
    data = models.Bank()
    yield data


@pytest.fixture
def sample_client() -> models.Client:
    data = models.Client(
        client_number=1, name='Ivan', passport='0000 000000'
    )
    return data

@pytest.fixture(autouse=True)
def mock_admin_input(monkeypatch):
    answers = cycle(['admin', '123'])
    monkeypatch.setattr('builtins.input', lambda _: next(answers))