from flask import Flask,request,render_template,redirect,url_for,make_response
from datetime import datetime
app=Flask(__name__)
users={}
statements={}
@app.route('/')
def home():
    return render_template('home.html')
@app.route('/register',methods=['GET','POST'])
def register():
    if request.method=='POST':
        username=request.form['username'] #anusha
        password=request.form['password']#123
        pinno=request.form['pinno'] #123
        email_id=request.form['emailid'] #anusha@gmail.com
        if username not in users and username not in statements:
            users[username]={'emailid':email_id,'password':password,'pinno':pinno,'Amount':0} 
            #users={'anusha':{'emailid':'anusha@gmail.com','password':'123','pinno':'123','Amount':0}}
            statements[username]={'deposit':[],'withdraw':[]}
            return redirect(url_for('login'))
        else:
            return 'username already existed pls give new username'
    return render_template('register.html')
@app.route('/login',methods=['GET','POST'])
def login():
    if request.method=='POST':
        username=request.form['username'] #anusha
        password=request.form['password']
        pinno=request.form['pinno']
        if username in users:
            if users[username]['password']==password:
                if users[username]['pinno']==pinno:
                    resp=make_response(redirect(url_for('dashboard')))
                    resp.set_cookie('username',username)
                    return resp
                else:
                    return 'pinno was wrong'
            else:
                return 'password was wrong'
        else:
            return 'username was wrong'
    return render_template('login.html')
@app.route('/dashboard')
def dashboard():
    if request.cookies.get('username'):
        uname=request.cookies.get('username')
        return render_template('dashboard.html',uname=uname)
    else:
        return redirect(url_for('login'))
@app.route('/deposit',methods=['GET','POST'])
def deposit():
    if request.cookies.get('username'):
        if request.method=='POST':
            username=request.cookies.get('username') #anusha
            amount=int(request.form['amount']) #1500
            if amount>0:
                if amount<50000:
                    if amount%100 ==0:
                        users[username]['Amount']=users[username]['Amount']+amount
                        deposittime=datetime.now() #generates current time
                        depositedata=(amount,deposittime)
                        statements[username]['deposit'].append(depositedata)
                        return redirect(url_for('balance'))
                    else:
                        return f'{amount} The amount should be multiple of 100'
                else:
                    return f'{amount} exceeded than 50k'
            else:
                return f'{amount} should > 0'
        return render_template('deposit.html')
    else:
        return redirect(url_for('login'))
@app.route('/withdraw',methods=['GET','POST'])
def withdraw():
    if request.cookies.get('username'):
        if request.method=='POST':
            username=request.cookies.get('username') #anusha
            amount=int(request.form['amount']) #200
            bal_amount=users[username]['Amount'] #1900
            if amount>0:
                if amount<=bal_amount:
                    if amount%100 ==0:
                        users[username]['Amount']=bal_amount-amount
                        withdrawtime=datetime.now() 
                        withdrawdata=(amount,withdrawtime)
                        statements[username]['withdraw'].append(withdrawdata)
                        return redirect(url_for('balance'))
                    else:
                        return f'{amount} The amount should be multiple of 100'
                else:
                    return f'{amount} exceeded than balance amount'
            else:
                return f'{amount} should > 0'
        return render_template('withdraw.html')
    else:
        return redirect(url_for('login'))
@app.route('/balance')
def balance():
    if request.cookies.get('username'):
        username=request.cookies.get('username')
        balance_amount=users[username]['Amount']
        return render_template('balance.html',balance_amount=balance_amount)
    else:
        return redirect(url_for('login'))
@app.route('/statementsdata')
def statementsdata():
    if request.cookies.get('username'):
        username=request.cookies.get('username') #anusha
        deposit_statement=statements[username]['deposit']
        print(deposit_statement)
        withdraw_statement=statements[username]['withdraw']
        print(withdraw_statement)
        return render_template('statements.html',deposit_statement=deposit_statement,withdraw_statement=withdraw_statement)
    else:
        return redirect(url_for('login'))
@app.route('/logout')
def logout():
    if request.cookies.get('username'):
        resp=make_response(redirect(url_for('login')))
        resp.delete_cookie('username')
        return resp
    else:
        return 'pls login to logout'
@app.route('/accdelete')
def accdelete():
    if request.cookies.get('username'):
        username=request.cookies.get('username')
        users.pop(username)
        resp=make_response(redirect(url_for('home')))
        resp.delete_cookie('username')
        return resp
    else:
        return 'pls login to delete account'


app.run(use_reloader=True,debug=True)