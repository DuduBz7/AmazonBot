from playwright.sync_api import sync_playwright
from config import CDP_URL
import re
import csv
from datetime import datetime



def limpar_rastreio(texto):

    return re.sub(
        r'[^a-zA-Z0-9]',
        '',
        texto
    ).lower()



def analisar_pedido(page):

    url = page.url

    pedido = url.split("/order/")[1].split("/")[0]


    campo_rastreio = page.locator(
        "input.a-width-large"
    )


    if campo_rastreio.count() > 0:

        rastreio = campo_rastreio.first.input_value()

    else:

        rastreio = ""



    rastreio_limpo = limpar_rastreio(rastreio)



    if rastreio_limpo == "" or rastreio_limpo == "embreve":

        status = "SEM RASTREIO"

    else:

        status = "OK"



    return {
        "pedido": pedido,
        "rastreio": rastreio,
        "status": status
    }





def salvar_csv(pedidos):

    nome_arquivo = "pedidos_sem_rastreio.csv"


    with open(
        nome_arquivo,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as arquivo:


        escritor = csv.writer(arquivo)


        escritor.writerow([
            "Pedido",
            "Rastreio",
            "Status",
            "Data da verificacao"
        ])


        data = datetime.now().strftime(
            "%d/%m/%Y %H:%M:%S"
        )


        for pedido in pedidos:

            escritor.writerow([
                pedido["pedido"],
                pedido["rastreio"],
                pedido["status"],
                data
            ])



    print("\nArquivo criado:")
    print(nome_arquivo)






def encontrar_amazon(context):

    for aba in context.pages:

        url = aba.url.lower()

        if "amazon" in url:

            return aba


    return None





def main():

    print("===================================")
    print(" AMAZON TRACKER BOT ")
    print("===================================")



    with sync_playwright() as p:


        browser = p.chromium.connect_over_cdp(
            CDP_URL
        )


        context = browser.contexts[0]


        # Procura a aba da Amazon
        page = encontrar_amazon(context)



        if page is None:

            print(
                "\nNenhuma aba da Amazon encontrada."
            )

            print(
                "Abra a Amazon Seller Central antes de executar."
            )

            return




        print("\nPágina inicial:")
        print(page.url)




        pedidos_sem_rastreio = []

        pedidos_analisados = set()



        botoes = page.get_by_text(
            "Alterar envio",
            exact=True
        )


        total_elementos = botoes.count()

        total_pedidos = total_elementos // 2



        print("\nElementos encontrados:", total_elementos)

        print("Pedidos previstos:", total_pedidos)





        for i in range(total_pedidos):


            print("\n--------------------------------")
            print(
                f"Analisando pedido {i+1}/{total_pedidos}"
            )
            print("--------------------------------")



            botoes = page.get_by_text(
                "Alterar envio",
                exact=True
            )


            indice = i * 2



            try:


                botoes.nth(indice).click(
                    force=True
                )


                page.wait_for_timeout(2500)



                resultado = analisar_pedido(page)



                if resultado["pedido"] in pedidos_analisados:


                    print(
                        "Pedido repetido ignorado:",
                        resultado["pedido"]
                    )



                else:


                    pedidos_analisados.add(
                        resultado["pedido"]
                    )



                    print(
                        "Pedido:",
                        resultado["pedido"]
                    )

                    print(
                        "Rastreio:",
                        resultado["rastreio"]
                    )

                    print(
                        "Status:",
                        resultado["status"]
                    )



                    if resultado["status"] == "SEM RASTREIO":

                        pedidos_sem_rastreio.append(
                            resultado
                        )



                page.go_back()

                page.wait_for_timeout(2500)



            except Exception as erro:


                print(
                    "Erro:",
                    erro
                )


                page.go_back()

                page.wait_for_timeout(2500)







    print("\n===================================")
    print(" PEDIDOS SEM RASTREIO ")
    print("===================================")



    if pedidos_sem_rastreio:


        for pedido in pedidos_sem_rastreio:

            print(
                pedido["pedido"],
                "|",
                pedido["rastreio"]
            )


    else:

        print(
            "Nenhum pedido sem rastreio."
        )



    salvar_csv(
        pedidos_sem_rastreio
    )



    print("\nTotal analisados:")

    print(
        len(pedidos_analisados)
    )





if __name__ == "__main__":

    main()