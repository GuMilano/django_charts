from random import randint
from django.views.generic import TemplateView
from chartjs.views.lines import BaseLineChartView


class IndexView(TemplateView):
    template_name = 'index.html'

class DadosJSONView(BaseLineChartView):
    def get_labels(self):
        """ RETORNA 12 LABELS PARA A REPRESENTAÇÃO DO X """
        labels = [
            "Janeiro",
            "Fevereiro",
            "Março",
            "Abril",
            "Maio",
            "Junho",
            "Julho",
            "Agosto",
            "Setembro",
            "Outubro",
            "Novembro",
            "Dezembro"
        ]
        return labels
    
    def get_providers(self):
        """ RETORNA OS NOMES DOS DATASETS """
        datasets = [
            "Programação para Leigos",
            "Algoritmos e Lógica de Programação"
            "Programação em C"
            "Programação em Java"
            "Programação em Python"
            "Banco de Dados"
        ]
        return datasets
    
    def get_data(self):
        """
        RETORNA 6 DATASETS PARA PLOTAR O GRÁFICO
        
        CADA LINHA REPRESENTA UM DATASET
        CADA COLUNA REPRESENTA UM LABEL

        A QUANTIDADE DE DADOS PRECISA SER IGUAL AOS DATASETS/LABELS

        12 LABELS, ENTÃO 12 COLUNAS
        6 DATASETS, ENTÃO 6 LINHAS
        """
        dados = []
        for l in range(6):
            for c in range(12):
                dado = [
                    randint(1,100), #jan
                    randint(1,100), #fev
                    randint(1,100), #mar
                    randint(1,100), #abr
                    randint(1,100), #mai
                    randint(1,100), #jun
                    randint(1,100), #jul
                    randint(1,100), #ago
                    randint(1,100), #set
                    randint(1,100), #out
                    randint(1,100), #nov
                    randint(1,100), #dez
                ]
            dados.append(dado)
        return dados
