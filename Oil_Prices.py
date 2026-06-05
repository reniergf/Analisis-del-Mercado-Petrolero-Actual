import pandas as pd
import numpy as np
import time as t
import yfinance as yf
import requests as rq
import bs4
#linea 51 miel de valores para el insert
class EmpresaPetrolera:

    def __init__(self, nombre, ticker):

        self.nombre = nombre
        self.ticker = ticker

    def descargar_datos(self):

        data = yf.download(
            self.ticker,
            start="2026-01-01")

        return data


empresa1 = EmpresaPetrolera("ExxonMobil","XOM")
empresa2 = EmpresaPetrolera("Chevron","CVX")
empresa3 = EmpresaPetrolera("ConocoPhillips","COP")
empresa4 = EmpresaPetrolera("Occidental_Petroleum","OXY")
empresa5 = EmpresaPetrolera("EOG Resources","EOG")
empresa6 = EmpresaPetrolera("Marathon Petroleum","MPC")
empresa7 = EmpresaPetrolera("Valero_Energy","VLO")
empresa8 = EmpresaPetrolera("Phillips 66","PSX")
empresa9 = EmpresaPetrolera("Shell","SHEL")
empresa10 = EmpresaPetrolera("BP","BP")
empresa11 = EmpresaPetrolera("TotalEnergies","TTE")
empresa12 = EmpresaPetrolera("Equinor","EQNR")
empresa13 = EmpresaPetrolera("Eni","E")
empresa14 = EmpresaPetrolera("Repsol","REPYY")
empresa15 = EmpresaPetrolera("Petrobras","PBR")
empresa16 = EmpresaPetrolera("YPF","YPF")
empresa17 = EmpresaPetrolera("Gazprom","OGZPY")
empresa18 = EmpresaPetrolera("Saudi Aramco","2222.SR")
empresa19 = EmpresaPetrolera("WTI","CL=F")
empresa20 = EmpresaPetrolera("Brent","BZ=F")

datos = empresa20.descargar_datos()
df = pd.DataFrame(datos)
df.to_csv("Brent.csv")
#df= pd.read_csv("WTI.csv")
#miel dura
# valores = df.iloc[2].values
#print(valores[1])






