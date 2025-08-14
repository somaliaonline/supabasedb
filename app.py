from flask import Flask,render_template,redirect,request
from supabase import create_client, Client
url='https://fwjfqfqunsdsglnjiigk.supabase.co'
key='eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImZ3amZxZnF1bnNkc2dsbmppaWdrIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTQ5MzM0NDEsImV4cCI6MjA3MDUwOTQ0MX0.nO_ZShKXGNJD1OVdiMSqTnY4jWMLTRRniy8vF5SNj3c'
supabase: Client = create_client(url, key)
app = Flask(__name__)
@app.route('/')
def index():
    data = supabase.table('department').select('*').execute()
    students = data.data
    return render_template("index.html", students=students)
@app.route('/add_department', methods=['POST'])
def add_student():
    name = request.form['name']
    supabase.table('department').insert({
    'name': name, 
    }).execute()
    return redirect('/')
@app.route('/delete_student/<int:id>')
def delete_student(id):
    supabase.table('department').delete().eq('id', id).execute()
    return redirect('/')
@app.route('/edit_student/<int:id>',methods=['GET'])
def edit_student(id):
    student = supabase.table('department').select('*').eq('id',id).single().execute().data
    return render_template("edit.html", student=student)
@app.route('/update_student/<int:id>', methods=['POST'])
def update_student(id):
    name = request.form['name']
    supabase.table('department').update({
    'name': name,
    }).eq('id', id).execute()
    return redirect('/')
if __name__ == "__main__":
 app.run(debug=True)