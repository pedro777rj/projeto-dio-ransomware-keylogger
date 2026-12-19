from cryptography.fernet import Fernet
from pathlib import Path
PASTA_TESTES = Path(__file__).parent / "arquivos_teste"
def gerar_chave():
    return Fernet.generate_key()
def criptografar_conteudo(chave, conteudo):
    return Fernet(chave).encrypt(conteudo)
def descriptografar_conteudo(chave, conteudo):
    return Fernet(chave).decrypt(conteudo)
def salvar_chave(chave):
    pasta_chaves = Path(__file__).parent / "chaves"
    pasta_chaves.mkdir(exist_ok=True)
    arquivo_chave = pasta_chaves / "chave_teste.key"
    arquivo_chave.write_bytes(chave)
    return arquivo_chave
def salvar_arquivo_criptografado(caminho, conteudo):
    destino = caminho.with_suffix(caminho.suffix + ".enc")
    destino.write_bytes(conteudo)
    return destino
def main():
    chave = gerar_chave()
    arquivo_chave = salvar_chave(chave)

    print("Chave de teste criada com sucesso.")
    print(f"Chave salva em: {arquivo_chave}")

    arquivos = list(PASTA_TESTES.glob("*.txt"))

    for arquivo in arquivos:
        conteudo = arquivo.read_bytes()
        criptografado = criptografar_conteudo(chave, conteudo)
        destino = salvar_arquivo_criptografado(arquivo, criptografado)

        print(f"Arquivo de demonstração criado: {destino.name}")
if __name__ == "__main__":
    main()