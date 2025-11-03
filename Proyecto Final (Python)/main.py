from flask import Flask, render_template, request, redirect, url_for, flash
from flask_login import LoginManager, login_user, login_required, logout_user, current_user, UserMixin
from models import db, User, Player
from services.api_client import search_players, get_player_by_id
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('FLASK_SECRET', 'dev-secret')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///futbol.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Inicializar extensiones
db.init_app(app)
login_manager = LoginManager()
login_manager.login_view = 'login'
login_manager.init_app(app)


class UserModel(UserMixin):
    """Wrapper sencillo para integrar el modelo User con Flask-Login"""
    def __init__(self, user):
        self.user = user

    def get_id(self):
        return str(self.user.id)

    @property
    def username(self):
        return self.user.username

    @property
    def email(self):
        return self.user.email


@login_manager.user_loader
def load_user(user_id):
    u = User.query.get(int(user_id))
    if u:
        return UserModel(u)
    return None


@app.before_first_request
def create_tables():
    db.create_all()


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        if not username or not email or not password:
            flash('Rellena todos los campos')
            return redirect(url_for('register'))
        if User.query.filter((User.username==username)|(User.email==email)).first():
            flash('Usuario o email ya registrado')
            return redirect(url_for('register'))
        u = User(username=username, email=email)
        u.set_password(password)
        db.session.add(u)
        db.session.commit()
        flash('Cuenta creada. Puedes iniciar sesión.')
        return redirect(url_for('login'))
    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        identifier = request.form.get('identifier')
        password = request.form.get('password')
        user = User.query.filter((User.username==identifier)|(User.email==identifier)).first()
        if user and user.check_password(password):
            login_user(UserModel(user))
            flash('Has iniciado sesión')
            return redirect(url_for('index'))
        flash('Credenciales inválidas')
        return redirect(url_for('login'))
    return render_template('login.html')


@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Has cerrado sesión')
    return redirect(url_for('index'))


@app.route('/profile')
@login_required
def profile():
    return render_template('profile.html')


@app.route('/players')
def players():
    q = request.args.get('q')
    players = []
    if q:
        players = search_players(q)
    return render_template('players.html', players=players, q=q)


@app.route('/player/<api_id>')
def player_detail(api_id):
    player = get_player_by_id(api_id)
    return render_template('player_detail.html', player=player)


if __name__ == '__main__':
    app.run(debug=True)
