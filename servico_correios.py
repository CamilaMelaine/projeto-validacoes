import requests

class ServicoCorreios:
    def valida_cep_api(self, cep: str) -> bool:
        """
        Simula a validação de um CEP por serviço externo.
        """
        try:
            response = requests.get(f"https://api.exemplo.com/cep/{cep}")
            response.raise_for_status()
            data = response.json()
            return data.get("valido", False)
        except requests.exceptions.HTTPError:
            raise
