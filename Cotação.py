import requests
from tkinter import *

tela = Tk()
tela.geometry("500x5000+900+100")

título = "Conversor de moedas"

label_peso = Label(tela, text= "EUR:")
label_peso.grid(column=1,row=1,padx=20,pady=20)
peso = Entry(tela, text= "")
peso.grid(column=2,row=1,padx=20,pady=20)

label_altura = Label(tela, text= "BRL:")
label_altura.grid(column=1,row=2,padx=20,pady=20)
altura = Entry(tela, text= "")
altura.grid(column=2, row=2,padx=20,pady=20)

def pedido_api(cambio):
    string = "https://economia.awesomeapi.com.br/last/" + cambio
    url = requests.get(string)
    cotacao = url.json()
    cambio2 = cambio.replace("-","")

    cotacao_real = float(cotacao[cambio2]['bid'])
    valor = float(input('Qual o valor em Euros que deseja converter?'))
    r = valor * cotacao_real
    print(f'O valor convertido é de {round(r,2)} reais')
    return r

pedido_api("EUR-BRL")

