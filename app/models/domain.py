from dataclasses import dataclass, field
from datetime import datetime, time
from typing import List, Optional

@dataclass
class DadosPessoais:
    altura: Optional[float] = None  # cm
    peso: Optional[float] = None    # kg
    idade: Optional[int] = None
    sexo: Optional[str] = None      # 'masculino'|'feminino'|'outro'
    fumante: bool = False
    atividadeFisica: Optional[str] = None  # 'sedentario'|'leve'|'moderado'|'intenso'

    def atualizarDados(self, **kwargs):
        for k, v in kwargs.items():
            if hasattr(self, k):
                setattr(self, k, v)
        return self

    def calcularIMC(self) -> Optional[float]:
        if self.altura and self.peso and self.altura > 0:
            altura_m = self.altura / 100
            return round(self.peso / (altura_m ** 2), 2)
        return None

@dataclass
class MetaDiaria:
    quantidadeLitros: float = 2.0

    def calcularMeta(self, dados: DadosPessoais) -> float:
        # Base: 35 ml/kg (referência popular), ajustar por atividade e fumo
        if not dados or not dados.peso:
            return round(self.quantidadeLitros, 2)
        base_l = max(1.5, (dados.peso * 35) / 1000.0)
        if dados.atividadeFisica == 'moderado':
            base_l += 0.3
        elif dados.atividadeFisica == 'intenso':
            base_l += 0.6
        if dados.fumante:
            base_l += 0.2
        self.quantidadeLitros = round(base_l, 2)
        return self.quantidadeLitros

    def ajustarMeta(self, nova_meta_litros: float):
        self.quantidadeLitros = round(max(0.5, nova_meta_litros), 2)
        return self.quantidadeLitros

@dataclass
class RegistroIngestaoAgua:
    idRegistro: Optional[int] = None
    quantidade: int = 0      # ml
    horario: datetime = field(default_factory=datetime.utcnow)

    def registrarIngestao(self, quantidade_ml: int):
        self.quantidade = quantidade_ml
        self.horario = datetime.utcnow()
        return self

    @staticmethod
    def obterProgressoDiario(intakes_ml: List[int]) -> int:
        return sum(intakes_ml)

@dataclass
class Alerta:
    idAlerta: Optional[int] = None
    horario: time = field(default_factory=lambda: time(9,0))
    mensagem: str = 'Hora de beber água! 💧'
    enabled: bool = True

    def criarAlerta(self, horario: time, mensagem: Optional[str] = None):
        self.horario = horario
        if mensagem:
            self.mensagem = mensagem
        self.enabled = True
        return self

    def dispararNotificacao(self):
        # No backend, esse método seria um gatilho (ex: email/push). Aqui é simbólico.
        return {
            'horario': self.horario.isoformat(timespec='minutes'),
            'mensagem': self.mensagem,
            'enabled': self.enabled
        }

    def cancelarAlerta(self):
        self.enabled = False
        return self

@dataclass
class Historico:
    registros: List[RegistroIngestaoAgua] = field(default_factory=list)

    def gerarRelatorioDiario(self, day: datetime) -> int:
        dia = day.date()
        return sum(r.quantidade for r in self.registros if r.horario.date() == dia)

    def gerarRelatorioMensal(self, month: datetime) -> int:
        return sum(r.quantidade for r in self.registros if r.horario.year == month.year and r.horario.month == month.month)

@dataclass
class Usuario:
    nome: str
    email: str
    senha: str

    def cadastrar(self):
        # Persistência implementada nos handlers usando banco
        return {
            'nome': self.nome,
            'email': self.email
        }

    def autenticar(self, email: str, senha: str) -> bool:
        return self.email == email and self.senha == senha

    def atualizarDados(self, **kwargs):
        for k, v in kwargs.items():
            if hasattr(self, k):
                setattr(self, k, v)
        return self