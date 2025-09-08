from flask import Flask, render_template
import requests

app = Flask(__name__)


@app.route('/')
def index():
    try:
        response = requests.get('https://random.dog/woof.json')
        dog_image = response.json()['url']
    except:
        dog_image = "https://images.dog.ceo/breeds/retriever-golden/n02099601_100.jpg"

    return render_template('index.html', dog_image=dog_image)


if __name__ == '__main__':
    app.run(debug=True)