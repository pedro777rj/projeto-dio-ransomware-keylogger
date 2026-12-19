# Projeto DIO — Ransomware e Keylogger com Python

## Objetivo

Este projeto tem como objetivo demonstrar, em ambiente controlado e educativo, conceitos relacionados a ransomware e keylogger, seus riscos e medidas de prevenção.

## Tecnologias utilizadas

- Python 3
- Biblioteca Cryptography
- Tkinter
- Visual Studio Code
- Windows 11

## Estrutura do projeto

- `ransomware/`: demonstração de criptografia e recuperação de arquivos fictícios.
- `keylogger/`: demonstração educativa de eventos de teclado.
- `defesa/`: medidas de proteção.
- `analises/`: documentação técnica.
- `evidencias/`: registros visuais dos testes.

## Aviso de segurança

Todas as atividades foram realizadas em ambiente controlado, utilizando arquivos fictícios e demonstrações visíveis. Nenhuma captura oculta de teclas ou transmissão de informações foi implementada.

## Como executar

### Demonstração de criptografia

No terminal PowerShell, dentro da pasta principal do projeto:

```powershell
py .\ransomware\criptografar.py
```
### Demonstração de descriptografia

Para recuperar os arquivos de teste:

```powershell
py .\ransomware\descriptografar.py
```

### Demonstração educativa de Keylogger

Para abrir a demonstração:

```powershell
py .\keylogger\keylogger_demo.py
```