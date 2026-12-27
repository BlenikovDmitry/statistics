from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import create_engine


engine = create_engine("sqlite:///database.db", echo=True)

class Base(DeclarativeBase):
    pass


class Template(Base):
    __abstract__ = True
    id: Mapped[int] = mapped_column(primary_key = True, autoincrement = True)
    value: Mapped[float] = mapped_column()
    period: Mapped[str] = mapped_column()
    category: Mapped[str] = mapped_column()

class Credit(Template):
    __tablename__ = 'credit'

class CreditDebt(Template):
    __tablename__ = 'credit_debt'

class CreditOverdueDebt(Template):
    __tablename__ = 'credit_overdue_debt'

class Deposit(Template):
    __tablename__ = 'deposit'

class Mortgage(Template):
    __tablename__ = 'mortgage'


Base.metadata.create_all(engine)
