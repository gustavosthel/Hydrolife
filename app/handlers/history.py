import tornado.web
from app.handlers.base import BaseHandler
from app.utils import db

class HistoryHandler(BaseHandler):
    @tornado.web.authenticated
    async def get(self):
        uid = self.current_user.decode()
        daily = await db.fetch('SELECT day::date AS day, total_ml FROM v_daily_summary WHERE user_id=$1 ORDER BY day DESC LIMIT 30', uid)
        monthly = await db.fetch('SELECT month::date AS month, total_ml FROM v_monthly_summary WHERE user_id=$1 ORDER BY month DESC LIMIT 12', uid)
        self.render_template('history.html', title='Histórico', daily=daily, monthly=monthly)

class HistoryApiHandler(BaseHandler):
    @tornado.web.authenticated
    async def get(self):
        uid = self.current_user.decode()
        daily = await db.fetch('SELECT day::date AS day, total_ml FROM v_daily_summary WHERE user_id=$1 ORDER BY day', uid)
        monthly = await db.fetch('SELECT month::date AS month, total_ml FROM v_monthly_summary WHERE user_id=$1 ORDER BY month', uid)
        self.finish({'daily': [dict(r) for r in daily], 'monthly': [dict(r) for r in monthly]})