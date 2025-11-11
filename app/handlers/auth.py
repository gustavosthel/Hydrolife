import tornado.web
from passlib.hash import bcrypt
from app.handlers.base import BaseHandler
from app.utils import db

class RegisterHandler(BaseHandler):
    async def get(self):
        self.render_template('register.html', title='Criar conta')

    async def post(self):
        name = self.get_body_argument('name')
        email = self.get_body_argument('email').lower().strip()
        password = self.get_body_argument('password')
        phash = bcrypt.hash(password)
        try:
            row = await db.fetchrow(
                "INSERT INTO users(name, email, password_hash) "
                "VALUES($1,$2,$3) "
                "RETURNING id",
                name, email, phash
            )
        except Exception as e:
            self.set_status(400)
            return self.render_template('register.html', title='Criar conta',
                                        error='E-mail já cadastrado ou inválido.')
        self.set_secure_cookie('user_id', str(row['id']).encode(), httponly=True)
        self.redirect('/dashboard')

class LoginHandler(BaseHandler):
    async def get(self):
        self.render_template('login.html', title='Entrar')

    async def post(self):
        email = self.get_body_argument('email').lower().strip()
        password = self.get_body_argument('password')
        row = await db.fetchrow('SELECT id, password_hash, name FROM users WHERE email=$1', email)
        if not row or not bcrypt.verify(password, row['password_hash']):
            return self.render_template('login.html', title='Entrar', error='Credenciais inválidas.')
        self.set_secure_cookie('user_id', str(row['id']).encode(), httponly=True)
        self.redirect('/dashboard')

class LogoutHandler(BaseHandler):
    async def post(self):
        self.clear_cookie('user_id')
        self.redirect('/')
