from disciplina import Disciplina

class Aluno:
    def __init__(self, nome_param, matricula, curso): #construtor
        self.nome = nome_param
        self.matricula = matricula
        self.curso = curso
        self.disciplinas = [] # lista de obj tipo Disciplina
        self.notas_por_disciplina = {} # dict -> {nome_disciplina: [XX, YY]}

    def get_nome(self):
        return self.nome

    def matricular(self, disciplina: Disciplina):
        self.disciplinas.append(disciplina)
        self.notas_por_disciplina.setdefault(disciplina.nome, [])

    def adicionar_nota(self, disciplina: Disciplina, nota: float):
        self.notas_por_disciplina[disciplina.nome].append(nota)

    def media_por_disciplina(self, disciplina: Disciplina) -> float: # falar o tipo do valor de retorno
        notas = self.notas_por_disciplina.get(disciplina.nome) # recupera o array com as notas de cada disciplina
        return sum(notas)/len(notas)

    def exibir_boletim(self):
        print(self.disciplinas)
        print(self.notas_por_disciplina)

        for disciplina in self.disciplinas:
            media_d = self.media_por_disciplina(disciplina)
            print(f"Média do aluno em {disciplina.nome}: {media_d}")

