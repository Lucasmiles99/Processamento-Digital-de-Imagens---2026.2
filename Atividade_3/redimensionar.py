import os

class RedimensionadorPGM:

    def __init__(self, arquivo_entrada):
        self.arquivo_entrada = arquivo_entrada
        self.pasta_saida = "imagens_redimensionadas"

        self.largura = 0
        self.altura = 0
        self.valor_maximo = 255
        self.pixels = []

    def criar_pasta_saida(self):

        if not os.path.exists(self.pasta_saida):
            os.makedirs(self.pasta_saida)

    def ler_pgm(self):

        with open(self.arquivo_entrada, "r") as arquivo:

            dados = []

            for linha in arquivo:

                linha = linha.strip()

                if not linha:
                    continue

                if linha.startswith("#"):
                    continue

                if "#" in linha:
                    linha = linha.split("#")[0]

                dados.extend(linha.split())

        tipo = dados[0]

        if tipo != "P2":
            raise ValueError(
                "O arquivo informado não é um PGM ASCII tipo P2."
            )

        self.largura = int(dados[1])
        self.altura = int(dados[2])
        self.valor_maximo = int(dados[3])

        valores = list(map(int, dados[4:]))

        quantidade_esperada = self.largura * self.altura

        if len(valores) != quantidade_esperada:

            raise ValueError(
                "Quantidade de pixels diferente da resolução informada."
            )

        self.pixels = []

        indice = 0

        for y in range(self.altura):

            linha = []

            for x in range(self.largura):

                linha.append(valores[indice])

                indice += 1

            self.pixels.append(linha)

        print("Imagem carregada com sucesso!")
        print(
            f"Resolução original: "
            f"{self.largura} x {self.altura}"
        )
        print(
            f"Valor máximo: {self.valor_maximo}"
        )
        print()

    def salvar_pgm(
        self,
        nome_arquivo,
        imagem,
        largura,
        altura
    ):

        caminho = os.path.join(
            self.pasta_saida,
            nome_arquivo
        )

        with open(caminho, "w") as arquivo:

            arquivo.write("P2\n")

            arquivo.write(
                f"# {nome_arquivo}\n"
            )

            arquivo.write(
                f"{largura} {altura}\n"
            )

            arquivo.write(
                f"{self.valor_maximo}\n"
            )

            linha_texto = ""

            for linha_pixels in imagem:

                for pixel in linha_pixels:

                    texto = str(pixel)

                    if (
                        len(linha_texto)
                        + len(texto)
                        + 1
                        > 70
                    ):
                        arquivo.write(
                            linha_texto.rstrip()
                            + "\n"
                        )

                        linha_texto = ""

                    linha_texto += texto + " "

            if linha_texto:

                arquivo.write(
                    linha_texto.rstrip()
                    + "\n"
                )

        print(
            f"{nome_arquivo} criado: "
            f"{largura} x {altura}"
        )

    def redimensionar_vizinho(
        self,
        nova_largura,
        nova_altura
    ):

        imagem_saida = []

        escala_x = (
            self.largura / nova_largura
        )

        escala_y = (
            self.altura / nova_altura
        )

        for y in range(nova_altura):

            linha = []

            origem_y = int(
                y * escala_y
            )

            if origem_y >= self.altura:
                origem_y = self.altura - 1

            for x in range(nova_largura):

                origem_x = int(
                    x * escala_x
                )

                if origem_x >= self.largura:
                    origem_x = self.largura - 1

                pixel = self.pixels[
                    origem_y
                ][
                    origem_x
                ]

                linha.append(pixel)

            imagem_saida.append(linha)

        return imagem_saida

    def redimensionar_bilinear(
        self,
        nova_largura,
        nova_altura
    ):

        imagem_saida = []

        if nova_largura == 1:
            escala_x = 0
        else:
            escala_x = (
                (self.largura - 1)
                / (nova_largura - 1)
            )

        if nova_altura == 1:
            escala_y = 0
        else:
            escala_y = (
                (self.altura - 1)
                / (nova_altura - 1)
            )

        for y in range(nova_altura):

            linha = []

            origem_y = y * escala_y

            y0 = int(origem_y)
            y1 = min(
                y0 + 1,
                self.altura - 1
            )

            dy = origem_y - y0

            for x in range(nova_largura):

                origem_x = x * escala_x

                x0 = int(origem_x)
                x1 = min(
                    x0 + 1,
                    self.largura - 1
                )

                dx = origem_x - x0

                p00 = self.pixels[y0][x0]
                p10 = self.pixels[y0][x1]

                p01 = self.pixels[y1][x0]
                p11 = self.pixels[y1][x1]

                superior = (
                    p00 * (1 - dx)
                    + p10 * dx
                )

                inferior = (
                    p01 * (1 - dx)
                    + p11 * dx
                )

                valor = (
                    superior * (1 - dy)
                    + inferior * dy
                )

                valor = round(valor)

                valor = max(
                    0,
                    min(
                        self.valor_maximo,
                        valor
                    )
                )

                linha.append(valor)

            imagem_saida.append(linha)

        return imagem_saida

    def executar(self):

        self.criar_pasta_saida()

        self.ler_pgm()

        print(
            "Gerando imagens..."
        )

        print()

        imagem_80 = (
            self.redimensionar_vizinho(
                80,
                80
            )
        )

        self.salvar_pgm(
            "imagem_10x_menor_80x80.pgm",
            imagem_80,
            80,
            80
        )

        imagem_480 = (
            self.redimensionar_bilinear(
                480,
                320
            )
        )

        self.salvar_pgm(
            "imagem_480x320.pgm",
            imagem_480,
            480,
            320
        )

        imagem_hd = (
            self.redimensionar_bilinear(
                1280,
                720
            )
        )

        self.salvar_pgm(
            "imagem_HD_720p.pgm",
            imagem_hd,
            1280,
            720
        )

        imagem_full_hd = (
            self.redimensionar_bilinear(
                1920,
                1080
            )
        )

        self.salvar_pgm(
            "imagem_FULL_HD_1080p.pgm",
            imagem_full_hd,
            1920,
            1080
        )

        imagem_4k = (
            self.redimensionar_bilinear(
                3840,
                2160
            )
        )

        self.salvar_pgm(
            "imagem_4K_interpolada.pgm",
            imagem_4k,
            3840,
            2160
        )

        del imagem_4k

        imagem_8k = (
            self.redimensionar_bilinear(
                7680,
                4320
            )
        )

        self.salvar_pgm(
            "imagem_8K_interpolada.pgm",
            imagem_8k,
            7680,
            4320
        )

        del imagem_8k

        print()
        print(
            "Todas as imagens foram "
            "geradas com sucesso!"
        )

if __name__ == "__main__":

    programa = RedimensionadorPGM(
        "Entrada_EscalaCinza.pgm"
    )

    programa.executar()