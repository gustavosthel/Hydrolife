import tornado.web
from app.handlers.base import BaseHandler
from app.utils import db
from app.models.domain import DadosPessoais, MetaDiaria

class ProfileHandler(BaseHandler):
    @tornado.web.authenticated
    async def get(self):
        uid = self.current_user.decode()
        pdata = await db.fetchrow('SELECT * FROM personal_data WHERE user_id=$1', uid)
        goal = await db.fetchrow('SELECT liters FROM daily_goal WHERE user_id=$1', uid)
        self.render_template('profile.html', title='Meus dados', pdata=pdata, goal=goal)

    @tornado.web.authenticated
    async def post(self):
        uid = self.current_user.decode()
        altura = self.get_body_argument('height_cm', None)
        peso = self.get_body_argument('weight_kg', None)
        idade = self.get_body_argument('age', None)
        sexo = self.get_body_argument('sex', None)
        fumante = self.get_body_argument('smoker', 'false') == 'true'
        atividade = self.get_body_argument('activity_level', None)

        dados = DadosPessoais(
            altura=float(altura) if altura else None,
            peso=float(peso) if peso else None,
            idade=int(idade) if idade else None,
            sexo=sexo,
            fumante=fumante,
            atividadeFisica=atividade
        )
        # Upsert personal data
        await db.execute(
            "INSERT INTO personal_data(user_id, height_cm, weight_kg, age, sex, smoker, activity_level) "
            "VALUES($1,$2,$3,$4,$5,$6,$7) "
            "ON CONFLICT (user_id) DO UPDATE SET "
            "height_cm=EXCLUDED.height_cm, "
            "weight_kg=EXCLUDED.weight_kg, "
            "age=EXCLUDED.age, "
            "sex=EXCLUDED.sex, "
            "smoker=EXCLUDED.smoker, "
            "activity_level=EXCLUDED.activity_level, "
            "updated_at=NOW()",
            uid, dados.altura, dados.peso, dados.idade, dados.sexo, dados.fumante, dados.atividadeFisica
        )

        # Calculate and upsert daily goal
        meta = MetaDiaria(2.0)
        litros = meta.calcularMeta(dados)
        await db.execute(
            "INSERT INTO daily_goal(user_id, liters) "
            "VALUES($1,$2) "
            "ON CONFLICT (user_id) DO UPDATE SET liters=EXCLUDED.liters, updated_at=NOW()",
            uid, litros
        )
        self.redirect('/dashboard')