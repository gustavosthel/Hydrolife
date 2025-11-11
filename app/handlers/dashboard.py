import tornado.web
from app.handlers.base import BaseHandler
from app.utils import db
from datetime import datetime, timezone

class DashboardHandler(BaseHandler):
    @tornado.web.authenticated
    async def get(self):
        uid = self.current_user.decode()
        today = datetime.now(timezone.utc).date()
        goal = await db.fetchrow('SELECT liters FROM daily_goal WHERE user_id=$1', uid)
        daily = await db.fetchrow('SELECT COALESCE(SUM(quantity_ml),0) AS total FROM water_intake WHERE user_id=$1 AND taken_at::date=$2', uid, today)
        alerts = await db.fetch('SELECT id, at_time, message, enabled FROM alerts WHERE user_id=$1 ORDER BY at_time', uid)
        user = await db.fetchrow('SELECT name FROM users WHERE id=$1', uid)
        self.render_template('dashboard.html', title='Dashboard', goal=goal, total_ml=daily['total'], alerts=alerts, user=user)