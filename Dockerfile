
# Step 1: Select Python base image
FROM python:3.11-slim

# Step 2: Create application directory
WORKDIR /app

# Step 3: Copy dependencies file
COPY requirements.txt .

# Step 4: Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Step 5: Copy Flask application
COPY app.py .

# Step 6: Document application port
EXPOSE 8000

# Step 7: Start application using Gunicorn
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "app:app"]
