from flask import Flask,redirect,url_for

app = Flask(__name__)

@app.route("/")
def home():
    return "well come to our info.in web site"


#1.building URL dynamicaly
@app.route("/success/<int:score>")
def success(score):
    return "you are pass "+str(score)

@app.route("/fail/<int:score>")
def fail(score):
    return "you are fail with "+str(score)

#result chacker
@app.route("/result/<int:score>")
def result(score):
    out=''
    if score >= 50:
        out = "success"
    else:
        out = 'fail'
    return redirect(url_for(out,score=score))

# @app.route("/success/<int:score>")
# def success(score):
#     if score >= 50:
#         return "pass"
#     else:
#         return "fail"


if __name__ == "__main__":
    app.run(debug=True)