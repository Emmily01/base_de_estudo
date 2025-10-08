from flask import render_template, request, redirect, url_for, flash
from sqlalchemy.orm import Session
from app import app, db
from app.models import User, Recipe, Student, Course

@app.route('/')
def index():
    return render_template('index.html')

# Usuários
@app.route('/users')
def users_list():
    users = db.session.query(User).all()
    return render_template('users.html', users=users)

@app.route('/users/add', methods=['GET', 'POST'])
def add_user():
    if request.method == 'POST':
        nome = request.form['nome']
        user = User(nome=nome)
        db.session.add(user)
        db.session.commit()
        flash('Usuário criado com sucesso!')
        return redirect(url_for('users_list'))
    return render_template('add_user.html')

# Receitas
@app.route('/recipes')
def recipes_list():
    recipes = db.session.query(Recipe).all()
    users = db.session.query(User).all()
    return render_template('recipes.html', recipes=recipes, users=users)

@app.route('/recipes/add', methods=['GET', 'POST'])
def add_recipe():
    users = db.session.query(User).all()
    if request.method == 'POST':
        name = request.form['name']
        user_id = int(request.form['user_id'])
        recipe = Recipe(name=name, user_id=user_id)
        db.session.add(recipe)
        db.session.commit()
        flash('Receita criada!')
        return redirect(url_for('recipes_list'))
    return render_template('add_recipe.html', users=users)
