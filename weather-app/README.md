# Weather Now - Full Stack Application

## Setup Instructions

1. **Install Python dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Set environment variables:**
   ```bash
   copy .env.example .env
   # Edit .env with your secret key
   ```

3. **Run the application:**
   ```bash
   python app.py
   ```

4. **Access the app:**
   Open http://127.0.0.1:5000 in your browser

## Security Features

- Input validation and sanitization
- Request timeouts to prevent hanging
- Error handling without exposing internals
- CSRF protection via Flask's built-in features
- Environment-based configuration

## Deployment

For production deployment:
1. Set `SECRET_KEY` environment variable
2. Use a production WSGI server (gunicorn)
3. Enable HTTPS
4. Configure proper logging