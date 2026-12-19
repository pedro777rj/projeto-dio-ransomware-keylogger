from cryptography.fernet import Fernet
from pathlib import Path

PASTA_TESTES = Path(__file__).parent / "arquivos_teste"
PASTA_CHAVES = Path(__file__).parent / "chaves"


def main():
    arquivo_chave = PASTA_CHAVES / "chave_teste.key"
    chave = arquivo_chave.read_bytes()
    fernet = Fernet(chave)

    for arquivo in PASTA_TESTES.glob("*.txt.enc"):
        conteudo = arquivo.read_bytes()
        recuperado = fernet.decrypt(conteudo)

        destino = arquivo.with_suffix("")
        destino.write_bytes(recuperado)

        print(f"Arquivo recuperado: {destino.name}")


if __name__ == "__main__":
    main()