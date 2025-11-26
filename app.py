import feedparser 
from flask import Flask, request, render_template


app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    items = []
    url=''

    if request.method == 'POST':
        url = request.form['rss_url']
        feed = feedparser.parse(url)
        if feed.bozo:
            items = [{'title': 'Invalid RSS feed URL', 'link': '#', 'summary': 'could not parse the feed.'}]

        else:
            items=feed.entries[:10]

    return render_template('index.html', items=items, url=url)

if __name__ == '__main__':
    app.run(debug=True)