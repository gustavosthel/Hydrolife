import os
import tornado.ioloop
import tornado.web
from tornado.options import define, options
from app.utils import db
from app.handlers.base import BaseHandler
from app.handlers.auth import RegisterHandler, LoginHandler, LogoutHandler
from app.handlers.dashboard import DashboardHandler
from app.handlers.profile import ProfileHandler
from app.handlers.intake import IntakeHandler, ProgressHandler
from app.handlers.alerts import AlertsHandler, AlertToggleHandler, AlertDeleteHandler, AlertsApiHandler
from app.handlers.history import HistoryHandler, HistoryApiHandler
from dotenv import load_dotenv
import asyncio  # <-- ADICIONE ISTO

load_dotenv()

def make_app():
    settings = dict(
        template_path=os.path.join(os.path.dirname(__file__), 'app', 'templates'),
        static_path=os.path.join(os.path.dirname(__file__), 'app', 'static'),
        cookie_secret=os.getenv('COOKIE_SECRET', 'CHANGE_ME'),
        login_url='/login',
        xsrf_cookies=True,
        debug=os.getenv('DEBUG', 'true').lower() == 'true',
    )

    class IndexHandler(BaseHandler):
        async def get(self):
            self.render_template('index.html', title='HydroLife — Beba água, viva melhor')

    return tornado.web.Application([
        (r"/", IndexHandler),
        (r"/register", RegisterHandler),
        (r"/login", LoginHandler),
        (r"/logout", LogoutHandler),
        (r"/dashboard", DashboardHandler),
        (r"/profile", ProfileHandler),
        (r"/intake", IntakeHandler),
        (r"/api/progress", ProgressHandler),
        (r"/alerts", AlertsHandler),
        (r"/alerts/(\d+)/toggle", AlertToggleHandler),
        (r"/alerts/(\d+)/delete", AlertDeleteHandler),
        (r"/api/alerts", AlertsApiHandler),
        (r"/history", HistoryHandler),
        (r"/api/history", HistoryApiHandler),
    ], **settings)

async def main():
    define('port', default=int(os.getenv('PORT', 8888)), help='HTTP port', type=int)
    app = make_app()
    await db.init_pool()
    app.listen(options.port)
    print(f"HydroLife rodando em http://localhost:{options.port}")
    await asyncio.Event().wait()

if __name__ == '__main__':
    tornado.ioloop.IOLoop.current().run_sync(main)