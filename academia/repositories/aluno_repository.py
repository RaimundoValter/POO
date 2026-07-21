from sqlalchemy.orm import Session
from models.aluno import AlunoModel


class AlunoRepository:

    def __init__(self, db_session: Session):
        self.session = db_session

    def salvar(self, aluno: AlunoModel) -> AlunoModel:
        self.session.add(aluno)
        self.session.commit()
        self.session.refresh(aluno)
        return aluno

    def buscar_por_cpf(self, cpf: str):
        return (
            self.session.query(AlunoModel)
            .filter(AlunoModel.cpf == cpf)
            .first()
        )

    def listar_todos(self):
        return self.session.query(AlunoModel).all()

    def excluir(self, aluno: AlunoModel):
        self.session.delete(aluno)
        self.session.commit()