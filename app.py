from aluno import Aluno
from disciplina import Disciplina

# criar um aluno
pedro = Aluno("Pedro Henrique", "123456", "Gastronomia")

nome_pedro = pedro.get_nome()
print(nome_pedro)

# criar as disciplinas
confeitaria = Disciplina("Confeitaria", "Prof. Andre")
panificacao = Disciplina("Panificação", "Prof. Alexandre")

confeitaria.exibir_infos()
panificacao.exibir_infos()

# matricular o aluno nas disciplinas
pedro.matricular(confeitaria)
pedro.matricular(panificacao)

# adicionando notas pro aluno por disciplina
pedro.adicionar_nota(confeitaria, 8)
pedro.adicionar_nota(confeitaria, 3)
pedro.adicionar_nota(panificacao, 10)
pedro.adicionar_nota(panificacao, 8)

print(pedro.exibir_boletim())