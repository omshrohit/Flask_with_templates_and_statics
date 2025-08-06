from flask import Flask,redirect,url_for,render_template,request

app = Flask(__name__)

@app.route("/")
def home():
    return render_template('index.html')


#1.building URL dynamicaly
@app.route("/success/<int:score>")
def success(score):
    return render_template('result.html',score=score)

@app.route("/fail/<int:score>")
def fail(score):
    return render_template('result.html',score=score)

#result chacker
@app.route("/result/<int:score>")
def result(score):
    out=''
    if score >= 50:
        out = "success"
    else:
        out = 'fail'
    return redirect(url_for(out,score=score))

@app.route("/submit",methods=['POST','GET'])
def submit():
    if request.method == 'POST':
        math = request.form['math']
        python = request.form['python']
        java = request.form['java']
        datascience = request.form['datascience']
        avg = (float(math)+float(python)+float(java)+float(datascience))/4
        # res=''
        # if avg >= 50:
        #     res = 'success'
        # else:
        #     res = 'fail'
        # return redirect(url_for(res,score=avg))
        return redirect(url_for('result',score=avg))
    return render_template('form.html')
if __name__ == "__main__":
    app.run(debug=True)