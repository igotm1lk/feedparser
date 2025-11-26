# RSS Feed Reader

A simple and elegant web application built with Flask that allows you to read and display RSS feeds. Enter any RSS feed URL and view the latest 10 articles in a clean, modern interface.

## Features

- 📰 Parse and display RSS feeds from any URL
- 🎨 Modern, responsive user interface
- ✅ Error handling for invalid RSS feed URLs
- 📱 Mobile-friendly design
- ⚡ Fast and lightweight

## Requirements

- Python 3.6 or higher
- Flask
- feedparser

## Installation

1. Clone or download this repository

2. Install the required dependencies:

```bash
pip install flask feedparser
```

Or create a `requirements.txt` file and install:

```bash
pip install -r requirements.txt
```

## Project Structure

```
RSSFeedReader/
│
├── app.py                 # Main Flask application
├── templates/
│   └── index.html        # HTML template for the web interface
├── static/
│   └── style.css         # CSS stylesheet
└── README.md             # This file
```

## Usage

1. Start the Flask application:

```bash
python app.py
```

2. Open your web browser and navigate to:

```
http://localhost:5000
```

3. Enter an RSS feed URL in the input field and click "Add Feed"

4. The application will display the latest 10 articles from the feed, including:
   - Article title (clickable link)
   - Article summary/description

## Example RSS Feed URLs

- BBC News: `http://feeds.bbci.co.uk/news/rss.xml`
- CNN: `http://rss.cnn.com/rss/edition.rss`
- TechCrunch: `https://techcrunch.com/feed/`
- Python.org: `https://www.python.org/jobs/feed/rss/`

## Error Handling

If an invalid RSS feed URL is provided, the application will display an error message indicating that the feed could not be parsed.

## Development

The application runs in debug mode by default. To disable debug mode, change `app.run(debug=True)` to `app.run(debug=False)` in `app.py`.

## License

This project is open source and available for personal and educational use.

## Author

Created as a simple RSS feed reader application.

