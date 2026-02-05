from flask import Flask,render_template,request,redirect,url_for
from flask_mysqldb import MySQL

app=Flask(__name__)

app.config['MYSQL_DB']='projecttwo'
app.config['MYSQL_USER']='root'
app.config['MYSQL_PASSWORD']='Pranali@272'
app.config['MYSQL_HOST']='localhost'
app.config['MYSQL_PORT']=3306

mysql=MySQL(app)


@app.route("/")
def index():
    return render_template('index.html')


@app.route("/reg")
def registerpage():
    return render_template('registration.html')


@app.route("/saveReg",methods=['GET','POST'])
def savedata():
    msg=""

    if request.method=='POST':
        complaintid=request.form['cid']
        complainttype=request.form['ctype']
        complaintdes=request.form['cdes']
        complaintpriority=request.form['cpriority']
        complaintstatus=request.form['status']

        
        cursor=mysql.connection.cursor()
        sql="insert into complaints(cid,ctype,cdes,cpriority,status) values(%s,%s,%s,%s,%s)"
        cursor.execute(sql,(complaintid,complainttype,complaintdes,complaintpriority,complaintstatus))
        mysql.connection.commit()

        msg="complaint has successfully added"

    return render_template('index.html',msg=msg)

@app.route("/show")
def viewcomplaint():
    cursor=mysql.connection.cursor()
    cursor.execute("select * from complaints")
    projecttwo=cursor.fetchall()
    mysql.connection.commit()

    return render_template('view.html',projecttwo=projecttwo)


@app.route("/delete/<int:cid>")
def deleteitem(cid):
    cursor=mysql.connection.cursor()
    sql="delete from complaints where cid=%s"
    cursor.execute(sql,(cid,))
    mysql.connection.commit()

    return redirect(url_for("viewcomplaint"))

@app.route("/edit/<int:cid>")
def editpage(cid):
    cursor=mysql.connection.cursor()
    sql="select * from complaints where cid=%s"
    cursor.execute(sql,(cid,))
    item=cursor.fetchone()
    mysql.connection.commit()

    return render_template('edit.html',item=item)


@app.route("/update",methods=['GET','POST'])
def updateitem():
    if request.method=='POST':
        cid=request.form['cid']
        ctype=request.form['ctype']
        cdes=request.form['cdes']
        cpriority=request.form['cpriority']
        status=request.form['status']

        cursor=mysql.connection.cursor()
        sql="update complaints set ctype=%s,cdes=%s,cpriority=%s,status=%s where cid=%s"
        cursor.execute(sql,(ctype,cdes,cpriority,status,cid))
        mysql.connection.commit()

    return redirect(url_for('viewcomplaint'))










if __name__=='__main__':
    app.run(debug=True)