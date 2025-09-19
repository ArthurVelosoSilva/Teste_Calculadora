# Calculadora com Testes de Unidade e Integração

Projeto de exemplo para prática de **testes unitários e de integração** em Python.

## Estrutura
```
projeto_calculadora/
├── src/
│   └── calculadora.py
├── tests/
│   ├── __init__.py
│   ├── test_unidade.py
│   └── test_integracao.py
├── requirements.txt
├── README.md
└── relatorio.md
```

## Instalação
```bash
pip install -r requirements.txt
```

## Executar os testes
```bash
python -m unittest discover tests -v
```

## Executar com cobertura
```bash
coverage run -m unittest discover tests
coverage report
coverage html
```
