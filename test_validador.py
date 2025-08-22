import pytest
import requests
from validador import Validador

# ---------------- Fixtures ----------------
@pytest.fixture
def validador():
    return Validador()

# ---------------- Tests: validar_cpf ----------------
@pytest.mark.parametrize("cpf", ["12345678901", "98765432100"])
def test_validar_cpf_valido(validador, cpf):
    assert validador.validar_cpf(cpf) is True

@pytest.mark.parametrize("cpf", ["123", "abc123", "111111111111"])
def test_validar_cpf_invalido(validador, cpf):
    assert validador.validar_cpf(cpf) is False

def test_validar_cpf_tipo_invalido(validador):
    with pytest.raises(ValueError):
        validador.validar_cpf(12345678901)

# ---------------- Tests: validar_cnpj ----------------
@pytest.mark.parametrize("cnpj", ["12345678000199", "98765432000100"])
def test_validar_cnpj_valido(validador, cnpj):
    assert validador.validar_cnpj(cnpj) is True

@pytest.mark.parametrize("cnpj", ["123", "abc123", "111111111111111"])
def test_validar_cnpj_invalido(validador, cnpj):
    assert validador.validar_cnpj(cnpj) is False

def test_validar_cnpj_tipo_invalido(validador):
    with pytest.raises(ValueError):
        validador.validar_cnpj(12345678000199)

# ---------------- Tests: validar_cep ----------------
def test_validar_cep_valido_com_mock(mocker):
    mock_servico = mocker.patch("servico_correios.ServicoCorreios.valida_cep_api", return_value=True)
    validador = Validador()
    assert validador.validar_cep("12345678") is True
    mock_servico.assert_called_once_with("12345678")

def test_validar_cep_invalido_com_mock(mocker):
    mock_servico = mocker.patch("servico_correios.ServicoCorreios.valida_cep_api", return_value=False)
    validador = Validador()
    assert validador.validar_cep("87654321") is False
    mock_servico.assert_called_once_with("87654321")

def test_validar_cep_formato_invalido(validador):
    assert validador.validar_cep("abc123") is False

def test_validar_cep_tipo_invalido(validador):
    with pytest.raises(ValueError):
        validador.validar_cep(12345678)

def test_validar_cep_erro_conexao(mocker):
    mocker.patch("servico_correios.ServicoCorreios.valida_cep_api", side_effect=requests.exceptions.HTTPError)
    validador = Validador()
    with pytest.raises(requests.exceptions.HTTPError):
        validador.validar_cep("12345678")
