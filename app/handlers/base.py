import tornado.web
from typing import Optional

class BaseHandler(tornado.web.RequestHandler):
    def get_current_user(self) -> Optional[str]:
        return self.get_secure_cookie('user_id', max_age_days=30)

    def render_template(self, template_name: str, **kwargs):
        kwargs.setdefault('current_user', self.current_user.decode() if self.current_user else None)
        self.render(template_name, **kwargs)