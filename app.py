from flask import Flask,request,render_template,jsonify

app = Flask(__name__)

@app.route('/')
def home_page():
    return render_template('index.html')

@app.route('/math',methods = ['POST'])
def math_ops():
    if(request.method=='POST'):
        ops = request.form['operation']
        num1 = int(request.form['num1'])
        num2 = int(request.form['num2'])
        if ops =='add':
            r = num1 + num2
            result = f'the result of the sum of {num1} and {num2 } is {r}'
        
        if ops =='subtract':
            r = num1 - num2
            result = f"the result of the subtraction of numbers {num1} and {num2 } is {r}"
        
        if ops == 'multiply':
            r = num1 * num2
            result = f"the result of multiplication of the numbers {num1} and {num2} is {r}"
        
        if ops == 'divide':
            r = num1 / num2
            result = f"the result of division of the numbers {num1} and {num2} is {r}"
        
        return render_template('result.html' , result = result)


@app.route('/postman_action', methods = ['POST'])
def math_ops1():
    ops = request.json['operation']
    num1 = int(request.json['num1'])
    num2 = int(request.json['num2'])
    if ops =='add':
            r = num1 + num2
            result = f'the result of the sum of {num1} and {num2 } is {r}'
        
    elif ops =='subtract':
            r = num1 - num2
            result = f"the result of the subtraction of numbers {num1} and {num2 } is {r}"
        
    elif ops == 'multiply':
            r = num1 * num2
            result = f"the result of multiplication of the numbers {num1} and {num2} is {r}"
        
    elif ops == 'divide':
            r = num1 / num2
            result = f"the result of division of the numbers {num1} and {num2} is {r}"
        
    return jsonify(result)


if __name__ == '__main__':
    app.run(host="0.0.0.0")