import tornado.web
from app.handlers.base import BaseHandler
from app.utils import db
from datetime import datetime, timezone

class IntakeHandler(BaseHandler):
    @tornado.web.authenticated
    async def post(self):
        uid = self.current_user.decode()
        qty = int(self.get_body_argument('quantity_ml'))
        await db.execute('INSERT INTO water_intake(user_id, quantity_ml) VALUES($1,$2)', uid, qty)
        self.set_status(201)
        self.finish({'ok': True})

class ProgressHandler(BaseHandler):
    @tornado.web.authenticated
    async def get(self):
        uid = self.current_user.decode()
        today = datetime.now(timezone.utc).date()
        row = await db.fetchrow('SELECT COALESCE(SUM(quantity_ml),0) AS total FROM water_intake WHERE user_id=$1 AND taken_at::date=$2', uid, today)
        goal = await db.fetchrow('SELECT liters FROM daily_goal WHERE user_id=$1', uid)
        self.finish({'total_ml': row['total'], 'goal_l': float(goal['liters']) if goal else 2.0})