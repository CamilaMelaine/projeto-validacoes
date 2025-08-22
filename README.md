# Validador de Documentos e CEP
## Como rodar os testes
1. Clone o repositório:
   ```bash
   git clone https://github.com/seu-usuario/projeto-validacoes.git
   cd projeto-validacoes
   ```

2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

3. Execute os testes com cobertura:
   ```bash
   pytest --cov=./ --cov-report=term-missing
   ```

## 🛠️ Pipeline
Este repositório já está configurado com **GitHub Actions** para executar os testes automaticamente em cada push.
