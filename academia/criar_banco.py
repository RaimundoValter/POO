from config.database import Base, engine
from models.aluno import AlunoModel

print(Base.metadata.tables)

Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)

print("Banco criado com sucesso!")