from servico_correios import ServicoCorreios

class Validador:
    def __init__(self, servico_correios: ServicoCorreios = None):
        self.servico_correios = servico_correios or ServicoCorreios()

    def validar_cep(self, cep: str) -> bool:
        if not isinstance(cep, str):
            raise ValueError("CEP deve ser string")

        if len(cep) != 8 or not cep.isdigit():
            return False

        return self.servico_correios.valida_cep_api(cep)

    def validar_cpf(self, cpf: str) -> bool:
        if not isinstance(cpf, str):
            raise ValueError("CPF deve ser string")

        if len(cpf) != 11 or not cpf.isdigit():
            return False
        return True

    def validar_cnpj(self, cnpj: str) -> bool:
        if not isinstance(cnpj, str):
            raise ValueError("CNPJ deve ser string")

        if len(cnpj) != 14 or not cnpj.isdigit():
            return False
        return True
