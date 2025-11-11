# HydroLife — Monitoramento de ingestão de água 💧

Aplicação web moderna, minimalista e responsiva para ajudar você a manter uma rotina saudável de hidratação. Construída com **Python (Tornado)**, **PostgreSQL** e **HTML/CSS/JS** seguindo princípios **RAD** (protótipos rápidos, iteração e alta performance).

## 👀 Visão geral
- Cadastro/login seguro
- Dados pessoais (altura, peso, idade, sexo, fumante, atividade) e **IMC**
- **Meta diária personalizada** (35 ml/kg com ajustes de atividade e fumo)
- Registro rápido de ingestões (+200, +500…) com atualização **em tempo real**
- **Alertas** com notificações do navegador (PWA friendly)
- **Histórico** diário e mensal com gráficos (Chart.js)

## 🧱 Arquitetura
- **MVC**: `handlers` (controladores), `templates` (views), `models` (domínio)
- **Assíncrona**: `asyncpg` + Tornado
- **Banco**: PostgreSQL (`database/schema.sql`)

```
/hydrolife
 ├── app/
 │   ├── handlers/
 │   ├── models/
 │   ├── templates/
 │   ├── static/{css,js,images}
 │   └── utils/
 ├── database/schema.sql
 ├── main.py
 ├── requirements.txt
 └── README.md
```

## ⚙️ Setup
1. **Crie o banco** e aplique o schema:
   ```bash
   createdb hydrolife
   psql hydrolife -f database/schema.sql
   ```
2. **Configuração**: crie um arquivo `.env` na raiz com:
   ```env
   DATABASE_URL=postgresql://postgres:postgres@localhost:5432/hydrolife
   COOKIE_SECRET=troque_esta_chave_segura
   DEBUG=true
   ```
3. **Instale dependências** (ideal em venv):
   ```bash
   pip install -r requirements.txt
   ```
4. **Execute**:
   ```bash
   python main.py
   ```
5. Acesse **http://localhost:8888**.

## 🔐 Segurança
- Cookie seguro `httponly` para sessão
- Hash de senha com **bcrypt (passlib)**
- Proteção **XSRF** habilitada

## 🧮 Cálculo da meta de água
- Padrão: **35 ml/kg**
- +0.3 L para atividade *moderada*; +0.6 L para *intensa*
- +0.2 L se fumante
- Mínimo de 1.5 L/dia

> **Aviso**: valores são referenciais e **não substituem** orientação profissional.

## 📊 Gráficos e histórico
- **v_daily_summary** e **v_monthly_summary** otimizam consultas
- `static/js/history.js` usa Chart.js via CDN

## 🔔 Alertas
- Front-end agenda **Notificações do Navegador** nos horários salvos (se a aba estiver aberta). Para e-mail/push/background, integrar serviço (ex.: e-mail, Web Push com Service Worker, ou tarefas agendadas/Bull/CRON).

## 🧩 RAD Roadmap (exemplo)
| Etapa | Objetivo | Duração |
|------|----------|---------|
| 1 | Planejamento | 1 semana |
| 2 | Design (protótipos) | 1 semana |
| 3 | Construção | 3 semanas |
| 4 | Testes | 1 semana |
| 5 | Implantação | 1 semana |

## 🌓 Dark Mode (opcional)
Adapte CSS com `@media (prefers-color-scheme: dark)` ou alternância via classe.

## 📱 Design
- Paleta: Azul `#0077B6`, Azul claro `#90E0EF`, Branco `#FFFFFF`, Cinza suave `#CAF0F8`
- Fontes: **Poppins/Inter** (Google Fonts)
- UI minimalista com **Flexbox/Grid** e transições suaves

---
Feito com 💙 para promover bem-estar por meio da hidratação.