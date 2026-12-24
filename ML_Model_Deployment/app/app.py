from flask import Flask, request, render_template 
app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    bmi = None
    error = None
    if request.method == 'POST':
        try:
            # Get form values
            weight = float(request.form.get('weight', 0))
            height = float(request.form.get('height', 0))

            # Validate inputs
            if weight <= 0 or height <= 0:
                error = "Weight and height must be positive numbers."
            else:
                bmi = calc_bmi(weight, height)
        except ValueError:
            error = "Invalid input. Please enter numeric values."
    return render_template("bmi_calculator.html", bmi=bmi, error=error)

def calc_bmi(weight, height):
    return round(weight / ((height / 100) ** 2), 2)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True) 


