import tornado.web
from app.handlers.base import BaseHandler
from app.utils import db

class AlertsHandler(BaseHandler):
    @tornado.web.authenticated
    async def get(self):
        uid = self.current_user.decode()
        alerts = await db.fetch('SELECT id, at_time, message, enabled FROM alerts WHERE user_id=$1 ORDER BY at_time', uid)
        self.render_template('alerts.html', title='Alertas', alerts=alerts)

    @tornado.web.authenticated
    async def post(self):
        uid = self.current_user.decode()
        at_time = self.get_body_argument('at_time')  # 'HH:MM'
        message = self.get_body_argument('message', 'Hora de beber água! 💧')
        await db.execute('INSERT INTO alerts(user_id, at_time, message) VALUES($1,$2,$3)', uid, at_time, message)
        self.redirect('/alerts')

class AlertToggleHandler(BaseHandler):
    @tornado.web.authenticated
    async def post(self, alert_id):
        uid = self.current_user.decode()
        await db.execute('UPDATE alerts SET enabled = NOT enabled WHERE id=$1 AND user_id=$2', int(alert_id), uid)
        self.redirect('/alerts')

class AlertDeleteHandler(BaseHandler):
    @tornado.web.authenticated
    async def post(self, alert_id):
        uid = self.current_user.decode()
        await db.execute('DELETE FROM alerts WHERE id=$1 AND user_id=$2', int(alert_id), uid)
        self.redirect('/alerts')

class AlertsApiHandler(BaseHandler):
    @tornado.web.authenticated
    async def get(self):
        uid = self.current_user.decode()
        rows = await db.fetch('SELECT id, at_time, message, enabled FROM alerts WHERE user_id=$1 AND enabled=TRUE', uid)
        self.finish({'alerts': [dict(r) for r in rows]})