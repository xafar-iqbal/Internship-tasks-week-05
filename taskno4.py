from flask import Flask  
  
app = Flask(__name__)  
  
@app.route('/') def home():  
    return "Hello Home"  
  
@app.route('/about') def 
about():  
    return "Hello About"  
  
if __name__ == '__main__':  app.run(debug=True)  
